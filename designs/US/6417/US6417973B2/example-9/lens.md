# Zoom lens, 8 elements, 5.099 to 14.91 mm, f/2.67 to 4.524

- lens: US6417973B2/example-9
- source: US6417973B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.099 to 14.91
- f_number: 2.67 to 4.524
- half_field_deg: 26.1 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
8 elements and 2 aspheric surfaces. The focal length is 5.099 to 14.91 mm at f/2.67 to 4.524, with a
half field of 26.1 to 9.5 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.09894 | 2.6703 | 26.1 | 11.75854 | 3.55591 | 1 | 1.202422 |
| 2 | 8.67651 | 3.1805 | 16.1 | 4.46115 | 4.48388 | 3.41211 | 1.208377 |
| 3 | 14.91184 | 4.5238 | 9.5 | 1.5 | 14.0443 | 1 | 1.201546 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.7272 | 1.7 | 1.741 / 52.64 | element 1 |
| 2 | 25.6361 | 0.2 | air |  |
| 3 | 10.1939 | 0.7 | 1.834 / 37.16 | element 2 |
| 4 | 3.9946 | 2.6 | air |  |
| 5 | -13.0723 | 0.7 | 1.51633 / 64.14 | element 3 |
| 6 | 4.584 | 2.4 | 1.801 / 34.97 | element 4 |
| 7 | 18.7848 | d7 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 3.4629 | 1.9988 | 1.8061 / 40.92 | element 5, asphere |
| 10 | 9.4 | 0.5 | 1.84666 / 23.78 | element 6 |
| 11 | 2.6853 | 1 | air |  |
| 12 | 6.7541 | 1.5384 | 1.6935 / 53.21 | element 7, asphere |
| 13 | -20.9589 | d13 | air |  |
| 14 | 92.5426 | 1.7 | 1.48749 / 70.23 | element 8 |
| 15 | -17.7158 | d15 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -1.2756E-03 | 8.5469E-05 | -2.1534E-05 |
| 12 | 0 | 9.1402E-04 | -3.4104E-04 | 7.3193E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09894 | mm | 0.0204 | printed | lens table of Example 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2024 | mm | 0.006 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 8.67651 | mm | 0.0347 | printed | lens table of Example 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2024 | mm | 0.006 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 14.91184 | mm | 0.0596 | printed | lens table of Example 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2024 | mm | 0.00746 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
