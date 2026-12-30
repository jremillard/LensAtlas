# Relay from the field stop to the mask in a wafer stepper, 1.5x, 193 nm

- lens: US6856377B2/embodiment-1
- source: US6856377B2
- example: Embodiment 1, table 1 in text.md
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

- Object at a distance of 25 from surface 1.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.560289 | quartz |
| 2 | infinity | 29.375557 | air |  |
| 3 | -63.87177 | 31.1102 | 1.560289 | quartz |
| 4 | -160.61224 | 12.657986 | air | asphere |
| 5 | -175 | 55 | 1.560289 | quartz |
| 6 | -152.07942 | 1 | air |  |
| 7 | -430.32581 | 55 | 1.560289 | quartz |
| 8 | -222.28946 | 2 | air |  |
| 9 | 1712.61401 | 51 | 1.560289 | quartz |
| 10 | -350 | 801.57103 | air |  |
| 11 | 550 | 46 | 1.560289 | quartz |
| 12 | -2983.73036 | 282.830771 | air | asphere |
| 13 | infinity | 262.454464 | air | stop |
| 14 | 317.739 | 47 | 1.560289 | quartz, asphere |
| 15 | 2257.2316 | 365 | air |  |
| 16 | infinity | 10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.70927E-08 | 4.43278E-12 | -3.43354E-16 | 3.46932E-20 |
| 12 | 0 | 1.43095E-09 | -3.39535E-15 | 2.71042E-19 | -7.8496E-24 |
| 14 | 0 | -2.47493E-09 | -3.07173E-14 | 3.75792E-19 | -1.64443E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1.5 |  | 0.004 | printed | β, corrected, see the notes |
| bf | image distance |  | 10 | mm | 4 | printed | last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the wavelength or the index of an embodiment. The text says that all
  lenses are quartz and names 248 nm and 193 nm. Only 193 nm (index 1.560289) gives the printed
  magnification; with 248 nm it would be 1.45.
- The focal length of the first group (surfaces 3 to 10) is 373.71, printed is 373.66.
- The image is 2 to 4 mm in front of the mask surface. That is 0.2 % of the length and changes with
  the fifth decimal of the index.
- Corrected misprint: the magnification is printed as 0.5. The numbers of the table give 1.50, and
  the similar fourth embodiment prints 1.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
