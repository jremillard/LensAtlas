# Viewfinder, 7 elements, angular magnification 0.506 to 0.76

- lens: US5148308A/embodiment-2
- source: US5148308A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image type vari-focal viewfinder".
It has 7 elements with spherical surfaces only. The angular magnification is 0.506 to 0.76. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d6 |
|---|---|---|---|
| 1 | 0.5062 | 1.871 | 9.625 |
| 2 | 0.63305 | 13.613 | 8.428 |
| 3 | 0.75959 | 21.418 | 7.235 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.936 | 3.6 | 1.49216 / 57.5 | element 1 |
| 2 | -124.98 | d2 | air |  |
| 3 | -82.0257 | 1.22 | 1.6968 / 55.52 | element 2 |
| 4 | -15.8138 | 0.96 | air |  |
| 5 | 22.212 | 2.4 | 1.6968 / 55.52 | element 3 |
| 6 | 93.396 | d6 | air |  |
| 7 | 18.6 | 3.6 | 1.7725 / 49.66 | element 4 |
| 8 | -5262.576 | 2.52 | air |  |
| 9 | infinity | 25.38 | 1.60342 / 38.01 | element 5 |
| 10 | infinity | 3 | air |  |
| 11 | infinity | 1.8 | 1.62041 / 60.27 | element 6 |
| 12 | -31.428 | 3.24 | air |  |
| 13 | 31.428 | 1.8 | 1.62041 / 60.27 | element 7 |
| 14 | infinity | 14.4 | air |  |
| 15 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| shift_L_1_1 | turn of the line of sight when lens component L_1 (surfaces 3 to 4) moves 0.1 mm sideways, absolute value | position 1 | 0.1803 | degree | 0.0054 | printed | table (B) in text.md |
| shift_L_1_2 | turn of the line of sight when lens component L_1 (surfaces 3 to 4) moves 0.1 mm sideways, absolute value | position 2 | 0.1295 | degree | 0.0039 | printed | table (B) in text.md |
| shift_L_1_3 | turn of the line of sight when lens component L_1 (surfaces 3 to 4) moves 0.1 mm sideways, absolute value | position 3 | 0.0957 | degree | 0.0031 | printed | table (B) in text.md |
| shift_G_2_1 | turn of the line of sight when lens unit G_2 (surfaces 3 to 6) moves 0.1 mm sideways, absolute value | position 1 | 0.2995 | degree | 0.009 | printed | table (B) in text.md |
| shift_G_2_2 | turn of the line of sight when lens unit G_2 (surfaces 3 to 6) moves 0.1 mm sideways, absolute value | position 2 | 0.2149 | degree | 0.0064 | printed | table (B) in text.md |
| shift_G_2_3 | turn of the line of sight when lens unit G_2 (surfaces 3 to 6) moves 0.1 mm sideways, absolute value | position 3 | 0.1586 | degree | 0.0051 | printed | table (B) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- No magnification is printed; the value is calculated. The printed table of how far the line of
  sight turns when a lens is moved sideways agrees within 3.1 % with the lens table and proves it.
- With the printed numbers the light leaves with -0.42, -0.42, -0.41 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
