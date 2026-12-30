# Relay from the field stop to the mask in a wafer stepper, 1.65x, 248 nm

- lens: US6856377B2/embodiment-3
- source: US6856377B2
- example: Embodiment 3, table 3 in text.md
- type: relay
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.65
- wavelength_um: 0.2484
- reading: AI

## Description

A long relay in the illumination part of a machine that prints chips. It images the edges of the
field stop (mask blind) on the mask. It forms one image on the way and needs only 7 lenses of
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
| 2 | infinity | 21.124917 | air |  |
| 3 | -59.9433 | 50.810073 | 1.50839 | quartz |
| 4 | -200 | 1.8565 | air | asphere |
| 5 | -219.38541 | 65.295175 | 1.50839 | quartz |
| 6 | -157.05786 | 2.026166 | air |  |
| 7 | -1400 | 59.425234 | 1.50839 | quartz |
| 8 | -260 | 20 | air |  |
| 9 | -2500 | 50 | 1.50839 | quartz |
| 10 | -307.27793 | 806.350295 | air |  |
| 11 | 2731.17878 | 43.951905 | 1.50839 | quartz |
| 12 | -563.58811 | 519.354282 | air | asphere |
| 13 | 375 | 47.091327 | 1.50839 | quartz |
| 14 | 1738.57272 | 280 | air |  |
| 15 | infinity | 24.068901 | 1.50839 | quartz |
| 16 | -862.97805 | 170 | air | asphere |
| 17 | infinity | 6.645109 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 4.73802E-08 | 2.9546E-12 | -1.16621E-16 | 4.34687E-22 | 0 |
| 12 | 0 | 1.4389E-09 | 2.83663E-14 | -1.80112E-18 | 4.52456E-23 | -1.7136E-28 |
| 16 | 0 | 5.24949E-09 | 1.69937E-13 | -1.63315E-18 | 5.55397E-24 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1.65 |  | 0.004 | printed | β in table 3 |
| bf | image distance |  | 6.645109 | mm | 4 | printed | last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the wavelength or the index of an embodiment. The text says that all
  lenses are quartz and names 248 nm and 193 nm. Only 248 nm (index 1.50839) gives the printed
  magnification; with 193 nm it would be 1.86.
- The focal length of the first group (surfaces 3 to 10) is 376.71, printed is 385.036.
- The image is 2 to 4 mm in front of the mask surface. That is 0.2 % of the length and changes with
  the fifth decimal of the index.
- The table was read by an AI from the text of the patent and traced before it was taken.
