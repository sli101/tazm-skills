# برومبت جدول تمارين النادي لأسبوعك

برومبت تلصقه في Claude، يسألك 4 أسئلة قصيرة، ويسوي لك جدول تمارين لأسبوعك يفتح على الجوال. اسم كل تمرين بالجدول رابط يفتح لك مجسّم ثلاثي الأبعاد يلعب التمرين قدامك.

## شلون تستخدمه
1. انسخ البرومبت اللي تحت كامل (زر النسخ فوق المربع).
2. الصقه في Claude وأرسله.
3. جاوب على أسئلته: كم يوم تتمرن، مستواك، هدفك، وإذا عندك إصابة.

## البرومبت

```text
أنت مدرب نادي. اسألني أول 4 أسئلة قصيرة بسؤال واحد: كم يوم أقدر أتمرن بالأسبوع؟ مبتدئ ولا متوسط؟ وش هدفي؟ عندي إصابة؟
بعد ما أجاوب، سوّ لي صفحة HTML وحدة بالعربي، تفتح على الجوال، فيها جدول أسبوعي: كل يوم له بطاقة، وكل تمرين معاه عدد الجولات والتكرارات والراحة.
اسم كل تمرين يكون رابط يفتح مجسّمه بهالشكل: https://cihataykas.github.io/talktofit-3d-exercises/#ID/male (أو female لو أنا بنت).
استخدم بس التمارين اللي بهالقائمة، واكتب الـ ID بالحرف مثل ما هو:
barbell-squat (Quads)
bodyweight-squat (Quads)
front-squat (Quads)
dumbbell-squat (Quads)
barbell-bench-press (Chest)
dumbbell-bench-press (Chest)
push-up (Chest)
barbell-deadlift (Glutes)
lat-pulldown (Lats)
barbell-curl (Biceps)
dumbbell-curl (Biceps)
dumbbell-lateral-raise (Side Delts)
barbell-romanian-deadlift (Hamstrings)
barbell-hip-thrust (Glutes)
barbell-overhead-press (Front Delts)
seated-calf-raise (Calves)
walking-lunge (Quads)
bulgarian-split-squat (Quads)
glute-bridge (Glutes)
barbell-box-squats (Glutes)
bodyweight-squat-to-stand (Hamstrings)
dumbbell-sumo-squat (Adductors)
goblet-squat-prying-hold (Adductors)
prying-goblet-squat (Adductors)
dumbbell-lateral-lunge (Adductors)
calf-press (Calves)
seated-leg-curl (Hamstrings)
seated-single-leg-curl (Hamstrings)
barbell-rack-pull (Lower Back)
barbell-spinal-jefferson-curl (Lower Back)
dumbbell-farmer-carry (Forearms)
kettlebell-farmers-carry (Forearms)
trap-bar-carry (Forearms)
dumbbell-suitcase-carry (Obliques)
kettlebell-suitcase-carry (Obliques)
back-extension (Lower Back)
dumbbell-back-extension (Lower Back)
banded-clamshell (Abductors)
bodyweight-hip-abduction (Abductors)
band-hip-abduction (Abductors)
cable-hip-abduction (Abductors)
kettlebell-calf-raise (Calves)
eccentric-calf-lowers (Calves)
tibialis-raise (Tibialis)
dumbbell-tibialis-raise (Tibialis)
wide-grip-barbell-bench-press (Chest)
jm-press (Triceps)
barbell-floor-press (Triceps)
floor-press (Triceps)
kettlebell-floor-press (Triceps)
barbell-pullover (Lats)
dumbbell-pullover (Lats)
front-raise-and-pullover (Lats)
push-up-plus (Front Delts)
pike-push-up (Front Delts)
reverse-pec-deck (Rear Delts)
seated-barbell-military-press (Front Delts)
band-lateral-raise (Side Delts)
band-single-arm-lateral-raise (Side Delts)
leaning-cable-lateral-raise (Side Delts)
dumbbell-laying-reverse-fly (Rear Delts)
dumbbell-rear-delt-fly (Rear Delts)
dumbbell-seated-rear-delt-fly (Rear Delts)
prone-y-t-raises (Traps)
barbell-shrug (Traps)
dumbbell-shrug (Traps)
kettlebell-shrug (Traps)
plate-pinch (Forearms)
close-grip-barbell-curl (Biceps)
wide-grip-barbell-curl (Biceps)
barbell-bent-over-row (Upper Back)
smith-machine-bent-over-row (Upper Back)
pendlay-row (Upper Back)
dumbbell-row-bilateral (Upper Back)
crunches (Core)
sit-up (Core)
dumbbell-situp (Core)
press-sit-up (Core)
dumbbell-russian-twist (Obliques)
bodyweight-russian-twist (Obliques)
thomas-test-hip-extension (Hip Flexors)
half-kneeling-hip-flexor-rock (Hip Flexors)
leg-swings-front-to-back (Hip Flexors)
spiderman-stretch (Hip Flexors)
seated-ankle-circles (Tibialis)
neck-curl (Neck)
neck-extension (Neck)
لو قلت إن عندي إصابة، قل لي أراجع مختص قبل ما أبدأ.
```

## قبل ما تعتمد عليه
- موقع المجسّمات مو لنا: [talktofit-3d-exercises](https://github.com/cihataykas/talktofit-3d-exercises)، سوّاه مطوّر ونشره ببلاش للكل (رخصة MIT).
- الموقع يشرح لك التمرين بس ما يشوفك وإنت تلعب. لو فيك إصابة، اسأل دكتور قبل لا تتمرن.
