# Zoom lens, 25 elements, 11.048 to 85.74 mm

- lens: US4099845A/embodiment
- source: US4099845A
- example: Embodiment in text.md
- type: zoom lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.048 to 85.74
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens with aberration variation prevented
for focusing". It has 25 elements with spherical surfaces only. The focal length is 11.048 to 85.74
mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 26.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d14 | d22 | d25 | d44 |
|---|---|---|---|---|---|
| 1 | 11.048 | 0.93 | 0.63 | 54.94 | 6.23 |
| 2 | 85.74 | 54.7 | 0.56 | 1.2 | 6.23 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.33 | 2.2 | 1.6968 / 55.5 | element 1 |
| 2 | 39.89 | 18.59 | air |  |
| 3 | -133.94 | 2.2 | 1.64 / 60.2 | element 2 |
| 4 | 104.06 | 0.2 | air |  |
| 5 | 63.58 | 5.42 | 1.7552 / 27.5 | element 3 |
| 6 | 119.05 | 6.93 | air |  |
| 7 | -256.15 | 6.05 | 1.64 / 60.2 | element 4 |
| 8 | -71.72 | 9.98 | air |  |
| 9 | 91.28 | 2 | 1.84666 / 23.9 | element 5 |
| 10 | 44.17 | 0.3 | air |  |
| 11 | 45.31 | 10.7 | 1.64 / 60.2 | element 6 |
| 12 | 10744.54 | 0.2 | air |  |
| 13 | 61.85 | 8.2 | 1.64 / 60.2 | element 7 |
| 14 | -341.47 | d14 | air |  |
| 15 | 49.11 | 1 | 1.7725 / 49.7 | element 8 |
| 16 | 18.1 | 6.73 | air |  |
| 17 | -95.9 | 5 | 1.51118 / 51 | element 9 |
| 18 | -15.39 | 0.8 | 1.7725 / 49.7 | element 10 |
| 19 | 107.35 | 3.29 | air |  |
| 20 | -18.4 | 0.8 | 1.6968 / 55.5 | element 11 |
| 21 | 171.64 | 2.74 | 1.92286 / 21.3 | element 12 |
| 22 | -42.33 | d22 | air |  |
| 23 | -205.29 | 5.8 | 1.56873 / 63.1 | element 13 |
| 24 | -20.12 | 1.3 | 1.80518 / 25.4 | element 14 |
| 25 | -26.75 | d25 | air |  |
| 26 | infinity | 1.2 | air | stop |
| 27 | 39.93 | 8.64 | 1.6398 / 34.6 | element 15 |
| 28 | -46.85 | 1.4 | 1.7725 / 49.7 | element 16 |
| 29 | 47.16 | 5.3 | air |  |
| 30 | 309.5 | 6.54 | 1.48749 / 70.1 | element 17 |
| 31 | -38.22 | 1.4 | 1.8061 / 40.9 | element 18 |
| 32 | -79.47 | 0.29 | air |  |
| 33 | 432.87 | 4.43 | 1.51633 / 64.1 | element 19 |
| 34 | -89.34 | 18.4 | air |  |
| 35 | 92.89 | 8.8 | 1.48749 / 70.1 | element 20 |
| 36 | -31.68 | 1.5 | 1.8061 / 40.9 | element 21 |
| 37 | 79.14 | 0.3 | air |  |
| 38 | 57.15 | 8.69 | 1.51633 / 64.1 | element 22 |
| 39 | -46.05 | 0.2 | air |  |
| 40 | 56.22 | 1.4 | 1.7725 / 49.7 | element 23 |
| 41 | 26.29 | 10.76 | 1.51633 / 64.1 | element 24 |
| 42 | -87.86 | 6 | air |  |
| 43 | infinity | 72.6 | 1.51633 / 64.1 | element 25 |
| 44 | infinity | d44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 6.23 | mm | 0.06 | printed | Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 6.23 | mm | 0.06 | printed | Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. The calculated focal lengths are 11.05 and 85.7
  mm. The printed last distance of 6.23 is met within 0.02 mm at the short end and 0.04 mm at the
  long end, where the space d14 is printed with one decimal only.
- Surfaces 43 and 44 are flat: probably the color-splitting prism of a television camera.
- Stop: the patent lists a flat surface 26 without a name. The later patent US4124274A with the same
  rear part calls it the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
