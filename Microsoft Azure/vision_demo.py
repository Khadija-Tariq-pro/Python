from azure.cognitiveservices.vision.computervision import ComputerVisionClient
from azure.cognitiveservices.vision.computervision.models import VisualFeatureTypes
from msrest.authentication import CognitiveServicesCredentials


# Put your actual subscription key and endpoint here
subscription_key = "4Bu3U9rKVvecZT7V2nPHfHPBqEJlMSJOhMA5O7dVMHWstu8XsEgQJQQJ99BIACYeBjFXJ3w3AAAEACOG1E09"
endpoint = "https://computer-vision-ws-ai.cognitiveservices.azure.com/"
# Create client
client = ComputerVisionClient(endpoint, CognitiveServicesCredentials(subscription_key))

remote_image_url = "https://images.pexels.com/photos/32522678/pexels-photo-32522678.jpeg"

print("Analyzing image...")
analysis = client.analyze_image(remote_image_url, visual_features=[VisualFeatureTypes.description])

print("Description of the image:")
if not analysis.description.captions:
    print("No description detected.")
else:
    for caption in analysis.description.captions:
        print(f"'{caption.text}' with confidence {caption.confidence:.2f}")
