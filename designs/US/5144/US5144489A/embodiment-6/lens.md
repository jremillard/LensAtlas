# Zoom lens, 10 elements, 30.8 to 68.504 mm, f/4.1 to 9.1

- lens: US5144489A/embodiment-6
- source: US5144489A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.8 to 68.504
- f_number: 4.1 to 9.1
- half_field_deg: 34.15 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10 elements
with spherical surfaces only. The focal length is 30.8 to 68.504 mm at f/4.1 to 9.1, with a half
field of 34.15 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.31 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 30.8005 | 4.1 | 34.15 | 11.7446 | 3.919817 |
| 2 | 45.0013 | not given | not given | 5.8622 | 18.167468 |
| 3 | 68.5036 | 9.1 | 17.7 | 1.485 | 41.749574 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.677 | 3.3 | 1.77279 / 49.4 | element 1 |
| 2 | 32.535 | 2.6 | air |  |
| 3 | -34.947 | 2 | 1.84042 / 43.3 | element 2 |
| 4 | 11.428 | 8.6 | 1.58144 / 40.8 | element 3 |
| 5 | -54.425 | 0.6 | air |  |
| 6 | 29.087 | 2.4 | 1.77279 / 49.4 | element 4 |
| 7 | infinity | 0.5 | air |  |
| 8 | infinity | 3.6 | 1.54739 / 53.6 | element 5 |
| 9 | -10.707 | 1.7 | 1.86074 / 23 | element 6 |
| 10 | -16.676 | 2.62 | air |  |
| 11 | infinity | 1.2 | 1.7495 / 35.2 | element 7 |
| 12 | -98.185 | d12 | air |  |
| 13 | -19.316 | 3.3 | 1.79668 / 45.4 | element 8 |
| 14 | -13.297 | 2.5 | air |  |
| 15 | -12.755 | 1.2 | 1.80411 / 46.4 | element 9 |
| 16 | -26 | 3.6 | air |  |
| 17 | -13 | 1.3 | 1.62041 / 60.3 | element 10 |
| 18 | -38.074 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8005 | mm | 0.123 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.919 | mm | 0.0157 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 45.0013 | mm | 0.18 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.1651 | mm | 0.0727 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 68.5036 | mm | 0.274 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.7423 | mm | 0.167 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
