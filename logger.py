import requests


def save_log(
    building_name,
    additional_info,
    reference_url,
    nickname,
    status
):

    form_url = (
        "https://docs.google.com/forms/d/e/"
        "1FAIpQLSeWK3IArnmQB0T2lEhpO3ggNucOOhR-hUk6Xyd-rJUnWypC8w"
        "/formResponse"
    )

    data = {
        "entry.988594971": building_name,
        "entry.1078462960": additional_info,
        "entry.456317710": reference_url,
        "entry.983658972": nickname,
        "entry.1236407460": status,
    }

    requests.post(form_url, data=data)
