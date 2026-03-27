def remove_vowels(text):
    # Sesli harfleri tanımlıyoruz
    vowels = "aeıioöuüAEIİOÖUÜ"
    result = ""

    # Metindeki her karakteri kontrol et
    for char in text:
        if char not in vowels:
            result += char

    return result


# Kullanıcıdan veri alıyoruz
text = input("Bir metin gir: ")
new_text = remove_vowels(text)

print("Yeni metin:", new_text)
