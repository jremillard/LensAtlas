# Stereo endoscope with relay lenses, embodiment 3

- lens: US6976956B2/embodiment-3
- source: US6976956B2
- example: Table 2, embodiment 3, in text.md
- type: endoscope
- elements: 31
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.04211
- wavelength_um: 0.5876
- reading: AI

## Description

The whole lens train of one stereo endoscope for surgery, by Olympus. A tiny wide-angle lens at the
tip makes a picture, and three relay lenses of long glass rods carry it through the tube. Two such
tips side by side can share the relay lenses and give a picture for each eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 42 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.003.
- Field: object heights up to 24.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.7682 / 71.8 |  |
| 2 | infinity | 0.3 | air |  |
| 3 | 3.8772 | 1.527 | 1.883 / 40.8 |  |
| 4 | 0.7999 | 0.449 | air |  |
| 5 | infinity | 0.4 | 1.8061 / 40.9 |  |
| 6 | infinity | 2.774 | 1.8061 / 40.9 | stop |
| 7 | -2.6393 | 0.3 | air |  |
| 8 | -4.444 | 0.4 | 1.62004 / 36.3 |  |
| 9 | 13.0243 | 0.643 | 1.788 / 47.4 |  |
| 10 | -3.4953 | 0.3 | air |  |
| 11 | 6.6459 | 1.858 | 1.60311 / 60.7 |  |
| 12 | -1.6646 | 0.416 | 1.84666 / 23.8 |  |
| 13 | -2.4857 | 0.3 | air |  |
| 14 | -2.4171 | 0.4 | 1.78472 / 25.7 |  |
| 15 | -5.1842 | 0.4 | 1.6968 / 55.5 |  |
| 16 | -5.8028 | 7.5 | air |  |
| 17 | 17.0269 | 39.876 | 1.51633 / 64.1 |  |
| 18 | -9.1442 | 6.48 | 1.85026 / 32.3 |  |
| 19 | -25.2664 | 0.3 | air |  |
| 20 | 38.6357 | 1 | 1.8061 / 40.9 |  |
| 21 | infinity | 10 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | 1.8061 / 40.9 |  |
| 23 | -38.6357 | 0.3 | air |  |
| 24 | 25.2664 | 6.48 | 1.85026 / 32.3 |  |
| 25 | 9.1442 | 39.876 | 1.51633 / 64.1 |  |
| 26 | -17.0269 | 10 | air |  |
| 27 | 17.0269 | 39.876 | 1.51633 / 64.1 |  |
| 28 | -9.1442 | 6.48 | 1.85026 / 32.3 |  |
| 29 | -25.2664 | 0.3 | air |  |
| 30 | 38.6357 | 1 | 1.8061 / 40.9 |  |
| 31 | infinity | 10 | 1.51633 / 64.1 |  |
| 32 | infinity | 1 | 1.8061 / 40.9 |  |
| 33 | -38.6357 | 0.3 | air |  |
| 34 | 25.2664 | 6.48 | 1.85026 / 32.3 |  |
| 35 | 9.1442 | 39.876 | 1.51633 / 64.1 |  |
| 36 | -17.0269 | 10 | air |  |
| 37 | 17.0269 | 39.876 | 1.51633 / 64.1 |  |
| 38 | -9.1442 | 6.48 | 1.85026 / 32.3 |  |
| 39 | -25.2664 | 0.3 | air |  |
| 40 | 38.6357 | 1 | 1.8061 / 40.9 |  |
| 41 | infinity | 10 | 1.51633 / 64.1 |  |
| 42 | infinity | 1 | 1.8061 / 40.9 |  |
| 43 | -38.6357 | 0.3 | air |  |
| 44 | 25.2664 | 6.48 | 1.85026 / 32.3 |  |
| 45 | 9.1442 | 39.876 | 1.51633 / 64.1 |  |
| 46 | -17.0269 | 5.001 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | object at 42 mm | 5.001 | mm | 0.04 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. 42 mm is found by calculation: with this distance all nine tables of
  the patent give the printed image distance within 0.05 %.
- Magnification: not printed, it follows from the table.
- Aperture and field: not printed. The stop diameter is a choice. An object height of 24 mm at 42 mm
  is 30 degrees to the side, and the picture is sharp there.
- Behind the picture the light can go on to an eyepiece or a camera lens. The patent gives no
  numbers for them here.
- The table was read by an AI from the text of the patent and traced before it was taken.
