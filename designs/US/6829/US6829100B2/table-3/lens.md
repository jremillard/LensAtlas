# Zoom lens, 8 elements, 39 to 140 mm, f/5.8 to 12.8

- lens: US6829100B2/table-3
- source: US6829100B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39 to 140
- f_number: 5.8 to 12.8
- half_field_deg: 28.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 39 to 140 mm at f/5.8 to 12.8, with a half field of 28.5
degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 5.8 | 28.5 | 2.3 | 3.3 | 14.44 | 9.099404 |
| 2 | 70 | 9.5 | not given | 9.5 | 3.3 | 6.96 | 27.967406 |
| 3 | 110 | 10.4 | not given | 15.5 | 0.5 | 5.07 | 42.016774 |
| 4 | 140 | 12.8 | not given | 16.9 | 0.5 | 3.17 | 57.67611 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.49 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | -30.306 | 0.1 | air |  |
| 3 | 36.119 | 3.1 | 1.48749 / 70.2 | element 2 |
| 4 | -36.119 | d4 | air |  |
| 5 | -31.225 | 1 | 1.883 / 40.8 | element 3 |
| 6 | 11.466 | 2.68 | 1.80518 / 25.4 | element 4 |
| 7 | 74.351 | d7 | air |  |
| 8 | 13.341 | 1.93 | 1.84666 / 23.8 | element 5 |
| 9 | 9.336 | 4.2 | 1.58636 / 60.9 | element 6 |
| 10 | -25.111 | d10 | air | asphere |
| 11 | 43.284 | 2.8 | 1.58547 / 29.9 | element 7, asphere |
| 12 | -462.439 | 5.11 | air | asphere |
| 13 | -9.944 | 1.38 | 1.72916 / 54.7 | element 8 |
| 14 | -182.688 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 6.9652E-05 | -1.2665E-07 | 0 |
| 11 | 0 | 5.9835E-05 | -9.289E-07 | 1.0123E-08 |
| 12 | 0 | -2.0328E-05 | -8.0651E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.1 | mm | 0.051 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.47 | mm | 0.142 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 110 | mm | 0.44 | printed | lens table of Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.76 | mm | 0.231 | printed | lens table of Table 3 in text.md |
| f_4 | focal length | position 4 | 140 | mm | 0.56 | printed | lens table of Table 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 2.3 | mm | 0.07 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 27.9674),
  `bf_3` (calculated 42.0168), `bf_4` (calculated 57.6761). The patent means something else, or the
  number was misread.
