# Zoom lens, 11 elements, 5.19 to 49.81 mm, f/1.87

- lens: US6320701B1/embodiment-2
- source: US6320701B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.19 to 49.81
- f_number: 1.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Rear-focus-type zoom lens". It has 11
elements with spherical surfaces only. The focal length is 5.19 to 49.81 mm at f/1.87. The table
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
| 1 | 5.19 | 1.87 | not given | 1.54 | 28.82 | 4.19 | 0.62 | 5.815221 |
| 2 | 49.81 | 1.87 | not given | 28.32 | 2.04 | 4.81 | 0 | 5.815055 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.79 | 2.4 | 1.84665 / 23.9 | element 1 |
| 2 | 35.216 | 9.73 | 1.5168 / 64.2 | element 2 |
| 3 | -281.314 | 0.2 | air |  |
| 4 | 34.092 | 5.61 | 1.7725 / 49.6 | element 3 |
| 5 | 147.899 | d5 | air |  |
| 6 | -527.962 | 1 | 1.804 / 46.6 | element 4 |
| 7 | 8.946 | 4.19 | air |  |
| 8 | -60.493 | 1 | 1.51823 / 58.9 | element 5 |
| 9 | 9.475 | 3.52 | 1.84665 / 23.9 | element 6 |
| 10 | 27.891 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 480.683 | 2.78 | 1.74399 / 44.8 | element 7 |
| 13 | -40.854 | d13 | air |  |
| 14 | 12.75 | 4.8 | 1.60738 / 56.8 | element 8 |
| 15 | -71.065 | 0.89 | air |  |
| 16 | -23.499 | 7.49 | 1.84665 / 23.9 | element 9 |
| 17 | 15.157 | 0.73 | air |  |
| 18 | 47.588 | 2.54 | 1.71299 / 53.8 | element 10 |
| 19 | -17.019 | 0.4 | air |  |
| 20 | 12.029 | 2.83 | 1.63854 / 55.4 | element 11 |
| 21 | 110.783 | d21 | air |  |
| 22 | infinity | 5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.19 | mm | 0.0208 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.81 | mm | 0.0232 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 49.81 | mm | 0.199 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.81 | mm | 0.0249 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
