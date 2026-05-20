import os
import urllib.request
import json

screens = {
    "c9c7112c9b264b74abdd62bb68f08946": {
        "title": "Servers_List",
        "htmlUrl": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ8Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpbCiVodG1sXzJjMmNjYWE0NTk5OTQwZmRiZDRkNGJlOGFkODUwYWQ4EgsSBxCaipbVoQMYAZIBJAoKcHJvamVjdF9pZBIWQhQxNzkwMzgyMzYyNTM4NjUxMzg3OQ&filename=&opi=89354086",
        "imgUrl": "https://lh3.googleusercontent.com/aida/ADBb0uh9pM7_g6RDRKvWj25g7LCZxDfz4tOljBk8SjvAsMMIZMVYW0D4RA1BNaqenbSPYLH4ivyMxK6RYnuxQNZ8mzD0pCpQc-7CLFOdgm7WJzIbAd-ba48epQexlfBW-vQMcE8eCORdhFKyE89fwOK3tI3pMy6zl06Z3SmFIHqyu53gPi1qfkCbQ2kp3K53AYQPFbR6aMLSY7SYCm5m8CNFTxMyE0ArFWKF8hB5dn3TaPGjbZRIGQwb046I7cV_"
    },
    "da935d17ae5a43559851b861fccfbccc": {
        "title": "Dashboard",
        "htmlUrl": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ8Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpbCiVodG1sXzlmZjM5OWY0YjYzODRmMGQ4MTFjYWE0OTc3MmJiMDlmEgsSBxCaipbVoQMYAZIBJAoKcHJvamVjdF9pZBIWQhQxNzkwMzgyMzYyNTM4NjUxMzg3OQ&filename=&opi=89354086",
        "imgUrl": "https://lh3.googleusercontent.com/aida/ADBb0uiSAdt5fD7kEkqwPvJ7vs9iORP1S4lkSUe4gRBz6wokYfZ7khM9hBAgheOzpmoE3NhPSq_3dEdKojDbpvhkqet3pyNk3TZMNSCaflEOcaqqbMv1QboQmUVe_-1H0KLvjL8_-PcFljLRscIh3ACxOhYQ_DQpHoiAPIPJyEiR65Bzci5iMNe2j7wrjEP7Rruh9fMLbc7lxWyWa1YxYtzA7rY2cIO4SbJXx55nFomSMLhyiUaaGpWMswDb16UY"
    },
    "e3dfeb561e8848fbb3f5462b8fed79cf": {
        "title": "Add_Server_Flow",
        "htmlUrl": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ8Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpbCiVodG1sX2EwYTIxODJhNzA1MzQ0MTc5MmJkZWRkYTFkNzVhZDA3EgsSBxCaipbVoQMYAZIBJAoKcHJvamVjdF9pZBIWQhQxNzkwMzgyMzYyNTM4NjUxMzg3OQ&filename=&opi=89354086",
        "imgUrl": "https://lh3.googleusercontent.com/aida/ADBb0ui9IbBMYgQ4ve9kB4-VmKdpGkfdc3Rv-nuVfmh-WPrHZmf-gQcRSNgDgstKGbQbNF_D53cMz7FfY1cEEs88iO6HfVQ8Y1QAlP7Lc-A3NG3Pjc5vxVGwlCKKyufV18ZBF86U09of1LOJ6mYS3yzppCQ-XkbGakgSYoIRa12mPcdRj7xo4u-Iz8Xf1rWoJAJnBru1fbY_bOjw8aO4VNPz_VQntZQr52Ndv-rN_V0AysruO2iE73ugbE9mf8I"
    },
    "c80815220ef848f68fc9d6830a77e406": {
        "title": "Server_Detail",
        "htmlUrl": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ8Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpbCiVodG1sXzAwYTAyMjViMzQ2MTRjYjc4NzYyZWRiZTMzY2FjMjVjEgsSBxCaipbVoQMYAZIBJAoKcHJvamVjdF9pZBIWQhQxNzkwMzgyMzYyNTM4NjUxMzg3OQ&filename=&opi=89354086",
        "imgUrl": "https://lh3.googleusercontent.com/aida/ADBb0uireXnqgx9o8zAk5nPR6jmkVUrIEaQ-seIVH5Ub06E1lrqTNe4sQpl6oiBJL-WkbIv7eXwxrecVhTdfvBp7Yg2qTLhhxzNWs560vLBJFc7SE2LV2CfeanRxAaqOo-_891rq1zyxzQy09qLkwejQoh8Ju_aUvCJNVCgOPahuVwIyEVZl0D9A7Nwub0Wy9bAHJrHjmzbixh7NTgkGdAF3yD-FEgzYYKXy514bHLPQ8msbJw3_BZsXueIrGrSM"
    },
    "eaffd06b63ec43c583dfc4ae011b53ca": {
        "title": "Projects_List",
        "htmlUrl": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ8Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpbCiVodG1sXzRkN2Q3NzkxNDEyZjRhNjZhNmEwZmM4NDhjYmUyOTUwEgsSBxCaipbVoQMYAZIBJAoKcHJvamVjdF9pZBIWQhQxNzkwMzgyMzYyNTM4NjUxMzg3OQ&filename=&opi=89354086",
        "imgUrl": "https://lh3.googleusercontent.com/aida/ADBb0ujsEP-dTHu90CDcwuCAmhutNG8IIGn5pDAQKpSeKcUR-LG_yHp9jixJtFvUXd5obvwyF6eqESEpIMPUpGlS5cZij3NIjImlicpC5DTokXBdo5zs6yLvFuH047gv-I4ZI-aAv6sNgZ5zeZfldgcw-xJ86jEfuHW2906J635yJWbzsyVg1OnBhSTrwynzCkvTDsRARGZgdAVHC6gjKod1D7nvcGjSTD9AH02tBjP_kmU0RlKiddO7xWJuuCCP"
    },
    "c1a710fb3dcc4e138887fd78f4b72f97": {
        "title": "Add_Project_Flow",
        "htmlUrl": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ8Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpbCiVodG1sXzY2ZTczMzAwMjQ1MjQwMThhY2MyOWRiN2VlYWRhMGQzEgsSBxCaipbVoQMYAZIBJAoKcHJvamVjdF9pZBIWQhQxNzkwMzgyMzYyNTM4NjUxMzg3OQ&filename=&opi=89354086",
        "imgUrl": "https://lh3.googleusercontent.com/aida/ADBb0uj4o5BPehnmMr3C8i_mD8ks1CQ5otN4bon86n7KLvhS7juqWY3l2r9AdPK0aH-LNbALE-aW14v00Sen7vtC9_8FOsnpG4VWUnOFSQ36b7dvLR_dn4c_OIMHFAJLJF0qQxJGbJW6CUnDi2VnG3zhUBlOSx8rrO1uIKxJq77FpOw15DdjOd12ZsEAr6WHmMaj6aibfQTugcZAmgf2JeWvf0si7gSxgP_8CK5c8XHhRLcF5N6QySQZxHBtp3g"
    },
    "8d343143c83e4b469e7224ccfb5c8f94": {
        "title": "Project_Detail",
        "htmlUrl": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ8Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpbCiVodG1sXzAyYzA3NDU2ZDI5NzQ4MjhiYTQxM2Q1NTAwNDEwMmRiEgsSBxCaipbVoQMYAZIBJAoKcHJvamVjdF9pZBIWQhQxNzkwMzgyMzYyNTM4NjUxMzg3OQ&filename=&opi=89354086",
        "imgUrl": "https://lh3.googleusercontent.com/aida/ADBb0ugFiNu-G_FryMDQQUgN92kyUgLHyCoxG5KjWZ4hNL_5B1-eTaTVsVtkBJaLinDwFokvVov1JnKXLqvgUQ_wsh72w-xl6IRHKgepvO-X3KpEk2Wqnx-3Z0a9mytRhKLmeTNFsisgAX5C72Mbe2Nmuf58wA0YNsX4LDVig246VG9sF65qVDzStNKIbAeeJ3V-EY0Th632gMZsx1XovO63TF5A6OqadV0O--Al9OGStfSIrsbdFj1GBCMtF9I"
    },
    "8950e890dd8e4c77bcf363fcb0fe64f5": {
        "title": "Settings",
        "htmlUrl": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ8Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpbCiVodG1sXzI0Yjg1MzdhNzc5YjRhMmY5YmRmZDcxOTVjMjEwMzE3EgsSBxCaipbVoQMYAZIBJAoKcHJvamVjdF9pZBIWQhQxNzkwMzgyMzYyNTM4NjUxMzg3OQ&filename=&opi=89354086",
        "imgUrl": "https://lh3.googleusercontent.com/aida/ADBb0ujfb_6YsGQwNIAw55DBzWqz_5BYQvIWIE32gRCCNfwfO7p5pfXXj2TAvAN7_Np_M3aZ9hTyNp2Go8S8AlVXnPGmc7wi-E4LzeTvNvdtmb3USr4DO3WR8cXam6vdcjHmMyrInDUWY6SqQ7fj9DDCtVVGoO1Do2QRHr__4rrZ8banOqvQtPqDVHYPmDlU1rOUXyJKCSfb8UVfvE_RfXMvVU1RjMrKg1eG1x7GwywhiQ9MbCawPTEm871lVDjv"
    },
    "cf2de5ff617543c2bdf8c927156c4b9f": {
        "title": "Operation_Detail_Logs",
        "htmlUrl": "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ8Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpbCiVodG1sXzE4Y2QxZmQ3ZmI0NzQ3NjU4MzZmYjg0MGU4NmY3MDRhEgsSBxCaipbVoQMYAZIBJAoKcHJvamVjdF9pZBIWQhQxNzkwMzgyMzYyNTM4NjUxMzg3OQ&filename=&opi=89354086",
        "imgUrl": "https://lh3.googleusercontent.com/aida/ADBb0uiDLG2Ig3ZYHrq8kzjEEqATm3TfBDHHfGO1g88dn4xEmvVdDz2NZEPgTmxl7tatvMmMaPJ6a-QPQ0K4LXDycFy1NQz69Z63zbtmtTUbpt1MumDNxxZsN1TZCDRb0ydryc7zCs4DtRehiwLAK9yq9Rxnax5Jvw1R44N8lXq4RE9_oLQaDt1v6JJhHX542Ih-dwM_e5_Q2SNrxgGdk77hjsXPI3U2veVXvdKcLaisko6cMJY3PsyrBDmTWW-u"
    }
}

os.makedirs("screens", exist_ok=True)

for screen_id, data in screens.items():
    title = data["title"]

    html_path = f"screens/{title}.html"
    img_path = f"screens/{title}.png"

    print(f"Downloading {title} HTML...")
    urllib.request.urlretrieve(data["htmlUrl"], html_path)

    print(f"Downloading {title} Image...")
    req = urllib.request.Request(data["imgUrl"], headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response, open(img_path, 'wb') as out_file:
        out_file.write(response.read())

print("Done downloading screens.")
