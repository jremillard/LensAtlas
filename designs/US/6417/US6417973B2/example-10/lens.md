# Zoom lens, 8 elements, 5.14 to 14.923 mm, f/2.54 to 4.54

- lens: US6417973B2/example-10
- source: US6417973B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 14.923
- f_number: 2.54 to 4.54
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
8 elements and 3 aspheric surfaces. The focal length is 5.14 to 14.923 mm at f/2.54 to 4.54. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13995 | 2.535 | not given | 13.42993 | 3.14297 | 1 | 1.18618 |
| 2 | 8.70063 | 2.9786 | not given | 3.89672 | 4 | 3.21932 | 1.184512 |
| 3 | 14.92346 | 4.545 | not given | 1.5 | 15.13969 | 1 | 1.172072 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.8483 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 4.4897 | 3 | air |  |
| 3 | -23.159 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | 17.2403 | 0.2 | air |  |
| 5 | 11.6625 | 2.4 | 1.8061 / 40.92 | element 3, asphere |
| 6 | -23.7103 | 0.7 | 1.48749 / 70.23 | element 4 |
| 7 | 31.9693 | d7 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 3.9499 | 1.9988 | 1.8061 / 40.92 | element 5, asphere |
| 10 | 6.996 | 0.5 | 1.84666 / 23.78 | element 6 |
| 11 | 2.9591 | 0.4 | air |  |
| 12 | 3.2957 | 1.5384 | 1.6935 / 53.21 | element 7 |
| 13 | 6.5982 | d13 | air | asphere |
| 14 | 23.1151 | 2.4081 | 1.48749 / 70.23 | element 8 |
| 15 | -12.5018 | d15 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 3.7332E-04 | -4.9736E-06 | 3.5436E-07 |
| 9 | 0 | -2.1597E-04 | 3.7263E-05 | -5.1843E-06 |
| 13 | 0 | 4.4364E-03 | 5.7596E-04 | 1.651E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13995 | mm | 0.0206 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1864 | mm | 0.006 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 8.70063 | mm | 0.0348 | printed | lens table of Example 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.1864 | mm | 0.006 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 14.92346 | mm | 0.0597 | printed | lens table of Example 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.1864 | mm | 0.00746 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 1.17207). The
  patent means something else, or the number was misread.
