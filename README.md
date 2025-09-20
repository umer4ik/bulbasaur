## Development

To start using virtualenv run:

```
.\pokenv\Scripts\activate
```

to install something use pip, for example to install package Pillow run:

```
pip install Pillow
```

to run the app:

```
flask run --debug
```

## API endpoints

There are 2 endpoints

1. `POST` `/upload` accepts file named `file` from multipart/form-data; types that can be accepted: **jpeg, png, pdf, xlsx, docx, txt**; for images it creates 400x400 thumbnail; responses with the list of uploaded files metadata.

An example response for an image upload:

```json
{
    "data" {
        "thumbnail": "/2d7990a6-90e6-48a5-a33e-f4acbd942c60-Cat_August_2010-4-thumb.jpg",
        "type": "image/jpeg",
        "url": "/2d7990a6-90e6-48a5-a33e-f4acbd942c60-Cat_August_2010-4.jpg"
    },
    "status": 200
}
```


An example response for a non-image upload:

```json
{
    "data": {
        "thumbnail": null,
        "type": "application/pdf",
        "url": "/17986d2f-fd29-45b1-a52a-55e8fb7ea947-3060484515914150.pdf"
    },
    "status": 200
}
```

2. `GET` `/<filename>`, responses with an actual file. The thumbnails is accessible in this path too.