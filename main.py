from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView

class ModdingGuideApp(App):
    def build(self):
        root = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        title = Label(
            text='[b]TERMUX APP MODDING MASTER[/b]',
            markup=True,
            font_size='20sp',
            size_hint_y=None,
            height=50
        )
        root.add_widget(title)
        
        scroll = ScrollView()
        content = BoxLayout(orientation='vertical', size_hint_y=None, spacing=15)
        content.bind(minimum_height=content.setter('height'))
        
        guide_text = """
[b]1. Setup & Environment:[/b]
Pehle Termux me zaroori tools install karein:
pkg update && pkg install apktool apksigner openjdk-17 -y

[b]2. Decompile APK (APK Todna):[/b]
APK ko decode karne ke liye command:
apktool d app_name.apk -o decoded_folder
(Isse folder me Smali aur XML files aa jayengi).

[b]3. Editing Jankari (Smali & XML):[/b]
- App ka naam badalne ke liye: decoded_folder/res/values/strings.xml edit karein.
- Smali code me logic change karke features patch kiye jate hain.

[b]4. Rebuild APK (Wapas Jodna):[/b]
Changes karne ke baad wapas unsigned APK banayein:
apktool b decoded_folder -o unsigned.apk

[b]5. Signing (Installable Banana):[/b]
Keystore generate karein:
keytool -genkey -v -keystore key.jks -keyalg RSA -keysize 2048 -validity 10000 -alias myalias
Final sign command:
apksigner sign --ks key.jks --out final_mod.apk unsigned.apk
        """
        
        lbl = Label(
            text=guide_text,
            markup=True,
            font_size='13sp',
            size_hint_y=None,
            text_size=(340, None)
        )
        lbl.bind(texture_size=lambda instance, size: setattr(instance, 'height', size[1]))
        content.add_widget(lbl)
        scroll.add_widget(content)
        root.add_widget(scroll)
        
        return root

if __name__ == '__main__':
    ModdingGuideApp().run()
