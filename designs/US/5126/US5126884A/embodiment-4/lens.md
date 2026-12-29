# Zoom lens, 11 elements, 30.901 to 68.003 mm

- lens: US5126884A/embodiment-4
- source: US5126884A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.901 to 68.003
- f_number: not given
- half_field_deg: 34 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 30.901 to 68.003 mm, with a half field of 34 to
17.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.19 behind surface 12, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d20 |
|---|---|---|---|---|---|
| 1 | 30.9006 | not given | 34 | 8.8777 | 10.064358 |
| 2 | 51.8215 | not given | not given | 3.9392 | 31.171677 |
| 3 | 68.0031 | not given | 17.6 | 2.2035 | 47.523898 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.942 | 1.5 | 1.79668 / 45.4 | element 1 |
| 2 | 12.121 | 2.8 | air |  |
| 3 | 17.657 | 4.8 | 1.65128 / 38.2 | element 2 |
| 4 | -101.245 | 2.5 | air |  |
| 5 | -21.118 | 4.2 | 1.79631 / 40.9 | element 3 |
| 6 | -26.655 | 1.3 | air |  |
| 7 | 58.248 | 1 | 1.79631 / 40.9 | element 4 |
| 8 | 9.148 | 5.2 | 1.58267 / 46.5 | element 5 |
| 9 | -74.531 | 1.2 | air |  |
| 10 | 52.213 | 4.6 | 1.48749 / 70.4 | element 6 |
| 11 | -10.095 | 2 | 1.80518 / 25.4 | element 7 |
| 12 | -13.358 | 2.38 | air |  |
| 13 | -64.953 | 1.2 | 1.5186 / 69.9 | element 8 |
| 14 | -36.663 | d14 | air |  |
| 15 | -39.202 | 2.46 | 1.79631 / 40.9 | element 9 |
| 16 | -15.799 | 1.76 | air |  |
| 17 | -15.013 | 1.1 | 1.713 / 53.9 | element 10 |
| 18 | -81.968 | 3.23 | air |  |
| 19 | -12.345 | 2.08 | 1.713 / 54 | element 11 |
| 20 | -60.583 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9006 | mm | 0.124 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.039 | mm | 0.0402 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 51.8215 | mm | 0.207 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.0844 | mm | 0.124 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 68.0031 | mm | 0.272 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.3623 | mm | 0.189 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the last two lenses of the first lens group.
