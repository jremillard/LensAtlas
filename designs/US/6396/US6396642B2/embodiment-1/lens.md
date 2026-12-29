# Zoom lens, 9 elements, 3.08 to 7.84 mm, f/1.36 to 1.46

- lens: US6396642B2/embodiment-1
- source: US6396642B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.08 to 7.84
- f_number: 1.36 to 1.46
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 9
elements with spherical surfaces only. The focal length is 3.08 to 7.84 mm at f/1.36 to 1.46. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d21 |
|---|---|---|---|---|---|---|
| 1 | 3.08 | 1.36 | not given | 19.12 | 1.2 | 4.766237 |
| 2 | 4.91 | not given | not given | 9.18 | 5.43 | 4.76614 |
| 3 | 7.84 | 1.46 | not given | 2.95 | 12.18 | 4.764808 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.35 | 1.07 | 1.62041 / 60.3 | element 1 |
| 2 | 11.08 | 4.46 | air |  |
| 3 | 63.39 | 1.01 | 1.7432 / 49.3 | element 2 |
| 4 | 11.69 | d4 | air |  |
| 5 | 34.72 | 3.07 | 1.84666 / 23.8 | element 3 |
| 6 | -20.86 | 3.43 | air |  |
| 7 | -8.79 | 0.78 | 1.84666 / 23.8 | element 4 |
| 8 | 72.37 | 0.27 | air |  |
| 9 | 443020.91 | 3.79 | 1.7432 / 49.3 | element 5 |
| 10 | -12.03 | 0.13 | air |  |
| 11 | 88.03 | 3.67 | 1.8061 / 40.9 | element 6 |
| 12 | -16.79 | d12 | air |  |
| 13 | infinity | 2.21 | air | stop |
| 14 | -7.78 | 2.14 | 1.84666 / 23.8 | element 7 |
| 15 | 19.4 | 0.22 | air |  |
| 16 | 33.85 | 3.6 | 1.7432 / 49.3 | element 8 |
| 17 | -9.51 | 0.09 | air |  |
| 18 | 12.27 | 2.79 | 1.7432 / 49.3 | element 9 |
| 19 | -42.03 | 0 | air |  |
| 20 | infinity | 5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.08 | mm | 0.0123 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.76 | mm | 0.019 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 4.91 | mm | 0.0196 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.76 | mm | 0.019 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 7.84 | mm | 0.0314 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.76 | mm | 0.019 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
