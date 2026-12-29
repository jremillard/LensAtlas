# Zoom lens, 11 elements, 5.15 to 49.43 mm, f/1.87

- lens: US6320701B1/embodiment-1
- source: US6320701B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.15 to 49.43
- f_number: 1.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Rear-focus-type zoom lens". It has 11
elements with spherical surfaces only. The focal length is 5.15 to 49.43 mm at f/1.87. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 1.87 | not given | 1.54 | 28.82 | 5.23 | 0 | 7.028411 |
| 2 | 49.43 | 1.87 | not given | 27.92 | 2.44 | 4.72 | 0.51 | 7.031239 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.79 | 2.4 | 1.84665 / 23.9 | element 1 |
| 2 | 35.216 | 9.73 | 1.5168 / 64.2 | element 2 |
| 3 | -281.314 | 0.2 | air |  |
| 4 | 34.092 | 5.61 | 1.7725 / 49.6 | element 3 |
| 5 | 151.397 | d5 | air |  |
| 6 | -189.542 | 1 | 1.8348 / 42.7 | element 4 |
| 7 | 10.061 | 4.19 | air |  |
| 8 | -46.845 | 1 | 1.60311 / 60.6 | element 5 |
| 9 | 9.78 | 3.52 | 1.84665 / 23.8 | element 6 |
| 10 | 34.815 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | -227.517 | 2.38 | 1.84665 / 23.8 | element 7 |
| 13 | -62.754 | d13 | air |  |
| 14 | 11.745 | 3.15 | 1.804 / 46.6 | element 8 |
| 15 | -101.48 | 0.48 | air |  |
| 16 | -31.717 | 7.36 | 1.84665 / 23.8 | element 9 |
| 17 | 10.212 | 1.95 | air |  |
| 18 | 36.137 | 2.4 | 1.755 / 52.3 | element 10 |
| 19 | -25.279 | 2.92 | air |  |
| 20 | 11.746 | 2.68 | 1.60311 / 60.6 | element 11 |
| 21 | 925.271 | d21 | air |  |
| 22 | infinity | 5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.02 | mm | 0.0281 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 49.43 | mm | 0.198 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.02 | mm | 0.0281 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
