# Relay from the field stop to the mask in a wafer stepper, 1.65x, 248 nm

- lens: US6856377B2/embodiment-2
- source: US6856377B2
- example: Embodiment 2, table 2 in text.md
- type: relay
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.65
- wavelength_um: 0.2484
- reading: AI

## Description

A long relay in the illumination part of a machine that prints chips. It images the edges of the
field stop (mask blind) on the mask. It forms one image on the way and needs only 8 lenses of
quartz, some of them aspheric. A real machine folds the path with mirrors; the file keeps it
straight.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index of quartz at 248.4 nm, not printed, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 29 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.50839 | quartz |
| 2 | infinity | 21.114186 | air |  |
| 3 | -59.96455 | 55.894461 | 1.50839 | quartz |
| 4 | -200 | 0.1 | air | asphere |
| 5 | -271.69694 | 72.376371 | 1.50839 | quartz |
| 6 | -162.27854 | 0.1 | air |  |
| 7 | -1660.39217 | 68.798551 | 1.50839 | quartz |
| 8 | -260 | 20 | air |  |
| 9 | -1834.57325 | 50 | 1.50839 | quartz |
| 10 | -372.31842 | 749.248818 | air |  |
| 11 | 1769.86775 | 43.951905 | 1.50839 | quartz |
| 12 | -456.85638 | 161.545765 | air |  |
| 13 | -257.4346 | 67.144322 | 1.50839 | quartz, asphere |
| 14 | -335.18262 | 329.920123 | air |  |
| 15 | 375 | 47.091327 | 1.50839 | quartz |
| 16 | 2334.56712 | 280 | air |  |
| 17 | infinity | 24.068901 | 1.50839 | quartz |
| 18 | -847.61554 | 170 | air | asphere |
| 19 | infinity | 6.645109 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 4.45803E-08 | 1.17442E-12 | 1.11309E-16 | -9.08996E-21 |
| 13 | 0 | -5.36867E-10 | -9.61133E-15 | 2.90287E-18 | -7.57484E-23 |
| 18 | 0 | 6.82176E-09 | -1.99473E-13 | 6.11477E-17 | -2.97951E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1.65 |  | 0.004 | printed | β in table 2 |
| bf | image distance |  | 6.645109 | mm | 4 | printed | last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the wavelength or the index of an embodiment. The text says that all
  lenses are quartz and names 248 nm and 193 nm. Only 248 nm (index 1.50839) gives the printed
  magnification; with 193 nm it would be 1.86.
- The focal length of the first group (surfaces 3 to 10) is 379.80, printed is 379.838.
- The image is 2 to 4 mm in front of the mask surface. That is 0.2 % of the length and changes with
  the fifth decimal of the index.
- The table was read by an AI from the text of the patent and traced before it was taken.
