# Zoom lens, 9 elements, 36 to 78.0003 mm

- lens: US5082360A/embodiments-1-to-3-master
- source: US5082360A
- example: Table 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 78.0003
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compound zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36 to 78.0003 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.325 behind surface 8, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d10 | d16 |
|---|---|---|---|
| 1 | 36 | 10.6254 | 9.5407 |
| 2 | 57.0001 | 4.2723 | 29.7181 |
| 3 | 78.0003 | 1.3401 | 49.8955 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.075 | 3.3 | 1.6516 / 58.5 | element 1 |
| 2 | 29.608 | 2.2 | air |  |
| 3 | -25.473 | 2 | 1.79668 / 45.4 | element 2 |
| 4 | 9.973 | 5.8 | 1.57501 / 41.4 | element 3 |
| 5 | -58.411 | 0.6 | air |  |
| 6 | 27.978 | 4.5 | 1.6228 / 57 | element 4 |
| 7 | -11.948 | 1.7 | 1.86074 / 23 | element 5 |
| 8 | -17.729 | 2.65 | air |  |
| 9 | 162.604 | 1.2 | 1.6727 / 32.2 | element 6 |
| 10 | -162.608 | d10 | air |  |
| 11 | -40.229 | 2.7 | 1.79504 / 28.6 | element 7 |
| 12 | -16.374 | 1.7 | air |  |
| 13 | -15.801 | 1.2 | 1.80384 / 33.9 | element 8 |
| 14 | -37.433 | 2.3 | air |  |
| 15 | -14.363 | 1.3 | 1.79668 / 45.4 | element 9 |
| 16 | -67.732 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.5407 | mm | 0.216 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 57.0001 | mm | 0.228 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.7181 | mm | 0.3420006 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 78.0003 | mm | 0.312 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.8955 | mm | 0.4680018 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between lenses L5 and L6. The place in this space is not printed.
- This is the master lens of the embodiments 1 to 3 and 6, without the conversion lens. A small
  converter behind the zoom lens slides in and gives a second, longer zoom range.
- Surface 8 is missing in the text of table 1. It was taken from tables 2, 3, 4 and 9, which list
  the same lens (-17.729, 2.65).
- The table was read by an AI from the text of the patent and traced before it was taken.
