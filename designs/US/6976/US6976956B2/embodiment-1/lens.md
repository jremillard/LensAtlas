# Stereo endoscope with relay lenses, embodiment 1

- lens: US6976956B2/embodiment-1
- source: US6976956B2
- example: Table 1, embodiment 1, in text.md
- type: endoscope
- elements: 31
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.04271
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
| 3 | 2.4658 | 0.563 | 1.883 / 40.8 |  |
| 4 | 0.7855 | 0.453 | air |  |
| 5 | infinity | 0.4 | 1.8061 / 40.9 |  |
| 6 | infinity | 3.34 | 1.8061 / 40.9 | stop |
| 7 | -2.7844 | 0.3 | air |  |
| 8 | -4.5712 | 0.4 | 1.62004 / 36.3 |  |
| 9 | 13.185 | 0.73 | 1.788 / 47.4 |  |
| 10 | -3.7741 | 0.3 | air |  |
| 11 | 6.2003 | 1.949 | 1.60311 / 60.7 |  |
| 12 | -1.6595 | 0.409 | 1.84666 / 23.8 |  |
| 13 | -2.4812 | 0.306 | air |  |
| 14 | -2.3688 | 0.4 | 1.78472 / 25.7 |  |
| 15 | -82.9824 | 0.4 | 1.6968 / 55.5 |  |
| 16 | -7.6931 | 7.5 | air |  |
| 17 | 17.7721 | 38.862 | 1.51633 / 64.1 |  |
| 18 | -8.3001 | 6.881 | 1.85026 / 32.3 |  |
| 19 | -24.9616 | 0.914 | air |  |
| 20 | 36.2005 | 1 | 1.8061 / 40.9 |  |
| 21 | infinity | 10.265 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | 1.8061 / 40.9 |  |
| 23 | -36.2005 | 0.914 | air |  |
| 24 | 24.9616 | 6.881 | 1.85026 / 32.3 |  |
| 25 | 8.3001 | 38.862 | 1.51633 / 64.1 |  |
| 26 | -17.7721 | 10 | air |  |
| 27 | 17.7721 | 38.862 | 1.51633 / 64.1 |  |
| 28 | -8.3001 | 6.881 | 1.85026 / 32.3 |  |
| 29 | -24.9616 | 0.914 | air |  |
| 30 | 36.2005 | 1 | 1.8061 / 40.9 |  |
| 31 | infinity | 10.265 | 1.51633 / 64.1 |  |
| 32 | infinity | 1 | 1.8061 / 40.9 |  |
| 33 | -36.2005 | 0.914 | air |  |
| 34 | 24.9616 | 6.881 | 1.85026 / 32.3 |  |
| 35 | 8.3001 | 38.862 | 1.51633 / 64.1 |  |
| 36 | -17.7721 | 10 | air |  |
| 37 | 17.7721 | 38.862 | 1.51633 / 64.1 |  |
| 38 | -8.3001 | 6.881 | 1.85026 / 32.3 |  |
| 39 | -24.9616 | 0.914 | air |  |
| 40 | 36.2005 | 1 | 1.8061 / 40.9 |  |
| 41 | infinity | 10.265 | 1.51633 / 64.1 |  |
| 42 | infinity | 1 | 1.8061 / 40.9 |  |
| 43 | -36.2005 | 0.914 | air |  |
| 44 | 24.9616 | 6.881 | 1.85026 / 32.3 |  |
| 45 | 8.3001 | 38.862 | 1.51633 / 64.1 |  |
| 46 | -17.7721 | 5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | object at 42 mm | 5 | mm | 0.04 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Thickness 19 is printed as 0.941. All other relay lenses have 0.914 at this place, and with it the
  image lies where the table says. So it is 0.914 here.
- Object distance: not printed. 42 mm is found by calculation: with this distance all nine tables of
  the patent give the printed image distance within 0.05 %.
- Magnification: not printed, it follows from the table.
- Aperture and field: not printed. The stop diameter is a choice. An object height of 24 mm at 42 mm
  is 30 degrees to the side, and the picture is sharp there.
- Behind the picture the light can go on to an eyepiece or a camera lens. The patent gives no
  numbers for them here.
- The table was read by an AI from the text of the patent and traced before it was taken.
