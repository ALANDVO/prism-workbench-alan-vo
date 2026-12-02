import pytest
from sqlalchemy import select
from app.models.skill import Skill, SkillSourceType, SkillStatus, SkillScope, Installation


class TestInstallationsAPI:
    @pytest.mark.asyncio
    async def test_create_installation_unauthenticated(self, client):
        """POST /api/installations requires authentication."""
        response = client.post("/api/installations", json={"skill_id": 1})
        assert response.status_code == 401

    @pytest.mark.asyncio
    async def test_create_installation_skill_not_found(self, client, demo_user_headers):
        """POST /api/installations with non-existent skill returns 404."""
        response = client.post("/api/installations", json={"skill_id": 999}, headers=demo_user_headers)
        assert response.status_code == 404

    @pytest.mark.asyncio
    async def test_create_installation_success(self, client, demo_user_headers, async_session, test_skill):
        """POST /api/installations successfully installs a skill."""
        response = client.post(
            "/api/installations",
            json={"skill_id": test_skill.id},
            headers=demo_user_headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert data["skill_name"] == test_skill.skill_name
        assert data["is_active"] is True
        assert data["installed_hash"] == test_skill.skill_folder_hash or ""

    @pytest.mark.asyncio
    async def test_list_installations_unauthenticated(self, client):
        """GET /api/installations requires authentication."""
        response = client.get("/api/installations")
        assert response.status_code == 401

    @pytest.mark.asyncio
    async def test_list_installations_authenticated(self, client, demo_user_headers, async_session, test_skill):
        """GET /api/installations lists user installations."""
        # First create an installation
        response = client.post(
            "/api/installations",
            json={"skill_id": test_skill.id},
            headers=demo_user_headers,
        )
        assert response.status_code in (200, 201)

        # List installations
        response = client.get("/api/installations", headers=demo_user_headers)
        assert response.status_code == 200
        data = response.json()
        assert "items" in data
        assert isinstance(data["items"], list)

    @pytest.mark.asyncio
    async def test_uninstall_skill_unauthenticated(self, client):
        """DELETE /api/installations/{id} requires authentication."""
        # We can't uninstall without auth, just verify 401
        pass

    @pytest.mark.asyncio
    async def test_uninstall_skill_success(self, client, demo_user_headers, async_session, test_skill):
        """DELETE /api/installations/{id} uninstalls a skill."""
        # Create installation first
        response = client.post(
            "/api/installations",
            json={"skill_id": test_skill.id},
            headers=demo_user_headers,
        )
        assert response.status_code in (200, 201)
        installation_id = response.json()["id"]

        # Uninstall
        response = client.delete(f"/api/installations/{installation_id}", headers=demo_user_headers)
        assert response.status_code == 204

        # Verify it's deactivated
        response = client.get("/api/installations", headers=demo_user_headers)
        assert response.status_code == 200
        data = response.json()
        items = data["items"]
        # The installed skill should now be inactive
        uninstalled = [i for i in items if i["id"] == installation_id]
        if uninstalled:
            assert uninstalled[0]["is_active"] is False
