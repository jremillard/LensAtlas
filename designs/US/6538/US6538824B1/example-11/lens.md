# Zoom lens, 8 elements, 5.0999 to 14.70617 mm, f/2.5214 to 4.5

- lens: US6538824B1/example-11
- source: US6538824B1
- example: Example 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.0999 to 14.70617
- f_number: 2.5214 to 4.5
- half_field_deg: 28.9 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
8 elements and 2 aspheric surfaces. The focal length is 5.0999 to 14.70617 mm at f/2.5214 to 4.5,
with a half field of 28.9 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.0999 | 2.5214 | 28.9 | 13.84782 | 1.91123 | 1.8912 | 0.372076 |
| 2 | 9.78208 | 3.5598 | 16.1 | 5.58395 | 8.49778 | 1 | 0.341359 |
| 3 | 14.70617 | 4.5 | 10.9 | 1.9 | 13.77965 | 1 | 0.338607 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.0608 | 1.48 | 1.84666 / 23.78 | element 1 |
| 2 | -210.3988 | 0.15 | air |  |
| 3 | 58.5014 | 0.7 | 1.8061 / 40.92 | element 2 |
| 4 | 6.9103 | 2.1504 | air |  |
| 5 | -3974000 | 0.7 | 1.7725 / 49.6 | element 3 |
| 6 | 22.4439 | 0.15 | air |  |
| 7 | 9.2836 | 1.68 | 1.84666 / 23.78 | element 4 |
| 8 | 17.7842 | d8 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 4.2409 | 2.9 | 1.8061 / 40.92 | element 5, asphere |
| 11 | -15240000 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 3.1782 | 0.8605 | air |  |
| 13 | 6.0183 | 1.66 | 1.8061 / 40.92 | element 7, asphere |
| 14 | 34.6909 | d14 | air |  |
| 15 | 34.2725 | 1.93 | 1.72916 / 54.68 | element 8 |
| 16 | -15.9762 | d16 | air |  |
| 17 | infinity | 1.01 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -4.0241E-04 | -2.3596E-05 | -1.8718E-06 |
| 13 | 0 | -6.4358E-04 | 5.1034E-06 | 5.9906E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.0999 | mm | 0.0204 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 9.78208 | mm | 0.0391 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 14.70617 | mm | 0.0588 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed image distance F_B is 1.0313. The table gives 0.34 to 0.37, so one of the plane plates
  is probably misprinted. The focal lengths do not depend on them. The last thickness is the
  paraxial focus.
