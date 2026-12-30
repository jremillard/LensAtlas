# Zoom lens, 7 elements, 4.505 to 12.894 mm, f/2.5 to 4.5

- lens: US6417973B2/example-1
- source: US6417973B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.505 to 12.894
- f_number: 2.5 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
7 elements and 3 aspheric surfaces. The focal length is 4.505 to 12.894 mm at f/2.5 to 4.5. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.50482 | 2.5014 | not given | 13.21884 | 2.16583 | 0.76457 | 1.202438 |
| 2 | 8.71981 | 3.5154 | not given | 4.97007 | 7.95914 | 0.59671 | 1.195931 |
| 3 | 12.89361 | 4.5 | not given | 2 | 13.39659 | 0.59784 | 1.191839 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -299.4763 | 0.8 | 1.8061 / 40.92 | element 1 |
| 2 | 10.7304 | 0.8 | 1.6935 / 53.21 | element 2 |
| 3 | 5.0005 | 2.3163 | air | asphere |
| 4 | 9.8142 | 1.0491 | 1.84666 / 23.78 | element 3 |
| 5 | 24.5391 | d5 | air |  |
| 6 | infinity | 1 | air | stop |
| 7 | 5.1442 | 4.9417 | 1.8061 / 40.92 | element 4, asphere |
| 8 | -24.5946 | 0.5 | 1.84666 / 23.78 | element 5 |
| 9 | 3.5926 | 0.2907 | air |  |
| 10 | 4.2678 | 1.1213 | 1.6935 / 53.21 | element 6 |
| 11 | 17.426 | d11 | air | asphere |
| 12 | 32.3232 | 1.3472 | 1.8061 / 40.92 | element 7 |
| 13 | -16.8384 | d13 | air |  |
| 14 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 15 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -9.7049E-04 | 1.6918E-08 | -1.9046E-06 |
| 7 | 0 | -3.2379E-04 | -3.5165E-07 | -1.0605E-06 |
| 11 | 0 | 2.0613E-03 | 8.677E-05 | 7.3857E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50482 | mm | 0.018 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2022 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.71981 | mm | 0.0349 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2022 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.89361 | mm | 0.0516 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2022 | mm | 0.00645 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 1.19593),
  `bf_3` (calculated 1.19184). The patent means something else, or the number was misread.
