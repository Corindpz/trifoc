from PIL import Image
import piexif

def add_fake_focal_length(image_path, focal_length_mm, output_path):
    # Charger l'image
    image = Image.open(image_path)
    
    # Créer une structure EXIF vide
    exif_dict = {"0th": {}, "Exif": {}, "GPS": {}, "1st": {}, "thumbnail": None}

    # Ajouter la focale sous forme de fraction (ex : 85mm = (8500, 100))
    exif_dict["Exif"][piexif.ExifIFD.FocalLength] = (int(focal_length_mm * 100), 100)

    # Générer les bytes EXIF
    exif_bytes = piexif.dump(exif_dict)

    # Sauvegarder l'image avec les nouvelles métadonnées
    image.save(output_path, "jpeg", exif=exif_bytes)
    print(f"Focale {focal_length_mm}mm ajoutée à {output_path}")

# Exemple d'utilisation
add_fake_focal_length("mariya-oliynyk-C6IApm7jzlA-unsplash.jpg", 35, "photo_focale_35mm2.jpg")
