# Zoom lens, 25 elements, 11.088 to 87.125 mm

- lens: US4124274A/tables-2-and-4
- source: US4124274A
- example: Tables 2, 3 and 4 in text.md
- type: zoom lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.088 to 87.125
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having closeup focusing control".
It has 25 elements with spherical surfaces only. The focal length is 11.088 to 87.125 mm. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 26.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d8 | d14 | d22 | d25 | d44 |
|---|---|---|---|---|---|---|---|
| 1 | 11.088 | 5.64 | 10.47 | 0.93 | 0.63 | 54.94 | 6.20804 |
| 2 | 87.125 | 5.64 | 10.47 | 54.73 | 0.56 | 1.2 | 5.621347 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.18 | 2.2 | 1.6968 / 55.5 | element 1 |
| 2 | 40 | 18.35 | air |  |
| 3 | -134.4 | 2.2 | 1.64 / 60.2 | element 2 |
| 4 | 104.56 | 0.2 | air |  |
| 5 | 63.59 | 6.52 | 1.7552 / 27.5 | element 3 |
| 6 | 118.37 | d6 | air |  |
| 7 | -255.4 | 7.41 | 1.64 / 60.2 | element 4 |
| 8 | -71.81 | d8 | air |  |
| 9 | 90.87 | 2 | 1.84666 / 23.9 | element 5 |
| 10 | 44.33 | 0.25 | air |  |
| 11 | 45.3 | 10.7 | 1.64 / 60.2 | element 6 |
| 12 | 15578.94 | 0.2 | air |  |
| 13 | 61.73 | 8.23 | 1.64 / 60.2 | element 7 |
| 14 | -369.63 | d14 | air |  |
| 15 | 49.11 | 1 | 1.7725 / 49.7 | element 8 |
| 16 | 18.1 | 6.73 | air |  |
| 17 | -96 | 5 | 1.51118 / 51 | element 9 |
| 18 | -15.39 | 0.8 | 1.7725 / 49.7 | element 10 |
| 19 | 107.35 | 3.3 | air |  |
| 20 | -18.39 | 0.8 | 1.6968 / 55.5 | element 11 |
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
| 35 | 92.9 | 8.8 | 1.48749 / 70.1 | element 20 |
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
| f_a | focal length of the first moving group | surfaces 1 to 6 | -57.12 | mm | 0.2 | printed | text.md, Table 2: F_1 |
| f_b | focal length of the second moving group | surfaces 7 to 8 | 153.67 | mm | 0.3 | printed | text.md, Table 2: f_2 |
| f_c | focal length of the fixed front group | surfaces 9 to 14 | 62.85 | mm | 0.1 | printed | text.md, Table 2: f_3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Front part (Table 2) and rear part (Table 4) joined, object at infinity. The patent prints neither
  the focal lengths of the complete lens nor its F-number; the calculated focal lengths are 11.09
  and 87.1 mm.
- For an object at 305.7 mm the space d6 is 15.54 and the space d8 is 6.07.
- The earlier patent US4099845A has nearly the same lens with a slightly different front part.
- Surfaces 43 and 44 are flat: probably the color-splitting prism of a television camera.
- The table was read by an AI from the text of the patent and traced before it was taken.
