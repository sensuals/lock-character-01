"""Lock the Character, Lock the Look: writes the entry formula."""
import os

ENTRY_LINES = [
    "SORA LOCK:paste every shot.",
    "1 SHEET front/3-4/side/back,6 expressions,mouths A-E-I-O-U,4 poses=REF. Anchors:Sora,3.5-heads,round face,cheek mole,indigo bob+white streak,coat #E8A33D,scarf #0E7C86,boots #C0392B;reject drift.",
    "2 SHOT 3-5s:[REF+anchors]+[1 action]+[camera/move]+[lighting 5600K]+[style flat2D];negative:new face/hair/outfit,extra fingers,morph,text. Seed 7319+shot#,ref .80,face .90,LoRA .70;freeze wardrobe/props/background,1 change/shot,log settings. Last frame=next start;cut on action,match eyeline/180.",
    "3 VOICE one profile:bright child +2st,145wpm,same clone;dialogue first,<=12 words/shot,.3s pauses,lip-sync phonemes +-40ms. Ambience -26dB,music -18dB ducked,SFX on contact only.",
    "4 FINISH deflicker,inpaint hands/eyes,interpolate 12-24fps,upscale 2x;export 1080x1920 H.264 CRF18 24fps -14LUFS. QC 5 anchors/shot,reject flicker>2f.",
    "FIX drift=ref .95,motion down;outfit=repeat anchors;flicker=denoise;lip=re-time;muddy=style down. 3 rerolls fail:reshoot,never redesign.",
]


def entry_text():
    return "\n".join(ENTRY_LINES)


def main():
    text = entry_text()
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
