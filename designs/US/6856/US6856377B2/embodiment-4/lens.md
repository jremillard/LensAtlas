# Relay from the field stop to the mask in a wafer stepper, 1.5x, 193 nm

- lens: US6856377B2/embodiment-4
- source: US6856377B2
- example: Embodiment 4, table 4 in text.md
- type: relay
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.5
- wavelength_um: 0.1934
- reading: AI

## Description

A long relay in the illumination part of a machine that prints chips. It images the edges of the
field stop (mask blind) on the mask. It forms one image on the way and needs only 6 lenses of
quartz, some of them aspheric. A real machine folds the path with mirrors; the file keeps it
straight.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index of quartz at 193.4 nm, not printed, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 24 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.560289 | quartz |
| 2 | infinity | 5.312634 | air |  |
| 3 | -236.97636 | 13 | 1.560289 | quartz |
| 4 | 230.60587 | 28.427249 | air | asphere |
| 5 | -128.33718 | 41 | 1.560289 | quartz |
| 6 | -144.30322 | 38.671058 | air | asphere |
| 7 | -835.56243 | 49 | 1.560289 | quartz |
| 8 | -244.65574 | 2 | air |  |
| 9 | 600 | 50 | 1.560289 | quartz |
| 10 | -655.08071 | 622.894601 | air |  |
| 11 | 1612.55882 | 46 | 1.560289 | quartz |
| 12 | -549.24551 | 734.69448 | air | asphere |
| 13 | 335.88422 | 47 | 1.560289 | quartz |
| 14 | 7562.75817 | 365 | air |  |
| 15 | infinity | 10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -3.21139E-07 | 1.70568E-11 | -5.7567E-15 | 3.60508E-19 |
| 6 | 0 | 1.65944E-08 | -2.92836E-12 | 4.88715E-17 | 7.91354E-20 |
| 12 | 0 | 2.30189E-09 | -6.23765E-15 | 5.25144E-19 | -1.14363E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1.5 |  | 0.004 | printed | β in table 4 |
| bf | image distance |  | 10 | mm | 4 | printed | last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the wavelength or the index of an embodiment. The text says that all
  lenses are quartz and names 248 nm and 193 nm. Only 193 nm (index 1.560289) gives the printed
  magnification; with 248 nm it would be 1.45.
- The focal length of the first group (surfaces 3 to 10) is 582.47, printed is 582.376.
- The image is 2 to 4 mm in front of the mask surface. That is 0.2 % of the length and changes with
  the fifth decimal of the index.
- The table was read by an AI from the text of the patent and traced before it was taken.
