def test_get_user_list_api(playwright):
    # API Request Context
    api_context = playwright.request.new_context()

    # GET Call
    response = api_context.get("https://reqres.in/api/users?page=2")

    # Assertions
    assert response.status == 200
    assert response.ok