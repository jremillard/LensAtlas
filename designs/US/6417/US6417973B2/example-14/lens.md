# Zoom lens, 7 elements, 4.5 to 12.9 mm, f/2.596 to 4.535

- lens: US6417973B2/example-14
- source: US6417973B2
- example: Example 14, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.9
- f_number: 2.596 to 4.535
- half_field_deg: 29.1 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
7 elements and 2 aspheric surfaces. The focal length is 4.5 to 12.9 mm at f/2.596 to 4.535, with a
half field of 29.1 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.50022 | 2.5959 | 29.1 | 11.49994 | 2.53628 | 0.92173 | 1.20936 |
| 2 | 8.68802 | 3.4326 | 16.1 | 3.44847 | 7.27553 | 1.87176 | 1.210296 |
| 3 | 12.89916 | 4.5355 | 11 | 1.5 | 14.45109 | 0.98646 | 1.207012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0734 | 0.7 | 1.7859 / 44.2 | element 1 |
| 2 | 5.1454 | 1.8 | air | asphere |
| 3 | 32.6348 | 0.7 | 1.7859 / 44.2 | element 2 |
| 4 | 7.1978 | 0.8 | air |  |
| 5 | 7.2194 | 1.8 | 1.84666 / 23.78 | element 3 |
| 6 | 17.2322 | d6 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | 5.5218 | 3 | 1.7725 / 49.6 | element 4 |
| 9 | -14.5871 | 0.2 | air |  |
| 10 | -10.6445 | 0.7 | 1.84666 / 23.78 | element 5 |
| 11 | 16.3389 | 0.7 | air |  |
| 12 | 18.1849 | 1.6 | 1.6935 / 53.21 | element 6 |
| 13 | 36.193 | d13 | air | asphere |
| 14 | 14.421 | 1.8 | 1.60311 / 60.64 | element 7 |
| 15 | -33.5831 | d15 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.0112E-04 | 2.0947E-05 | -1.4672E-06 |
| 13 | 0 | 2.2371E-03 | 5.3785E-05 | 8.2914E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50022 | mm | 0.018 | printed | lens table of Example 14 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2095 | mm | 0.006 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 8.68802 | mm | 0.0348 | printed | lens table of Example 14 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2095 | mm | 0.006 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 12.89916 | mm | 0.0516 | printed | lens table of Example 14 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2095 | mm | 0.00645 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
