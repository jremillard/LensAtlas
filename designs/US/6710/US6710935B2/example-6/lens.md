# Zoom lens, 8 elements, 39 to 135.289 mm, f/5.7 to 13

- lens: US6710935B2/example-6
- source: US6710935B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 135.289
- f_number: 5.7 to 13
- half_field_deg: 28.2 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and camera using the same".
It has 8 elements and 4 aspheric surfaces. The focal length is 39 to 135.289 mm at f/5.7 to 13, with
a half field of 28.2 to 8.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39 | 5.7 | 28.2 | 3.19 | 11.38 | 10.254049 |
| 2 | 72.598 | 8.6 | 16.0 | 7.86 | 5.61 | 32.000964 |
| 3 | 135.289 | 13 | 8.9 | 11.91 | 1.8 | 70.134854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.818 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | -114.092 | 0.2 | air |  |
| 3 | 26.229 | 3.11 | 1.497 / 81.54 | element 2 |
| 4 | -76.625 | d4 | air |  |
| 5 | -14.615 | 1 | 1.801 / 34.97 | element 3 |
| 6 | 42.069 | 0.67 | air |  |
| 7 | 16.567 | 4.14 | 1.60342 / 38.03 | element 4 |
| 8 | -11.63 | 1.04 | 1.79952 / 42.22 | element 5 |
| 9 | -34.852 | 0.2 | air |  |
| 10 | 76.502 | 2.81 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -14.495 | 1 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | -34.667 | 2.47 | 1.58423 / 30.49 | element 7, asphere |
| 14 | -27.436 | 3.82 | air | asphere |
| 15 | -9.2 | 1.5 | 1.741 / 52.64 | element 8 |
| 16 | -38.103 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | 1.10064E-04 | -1.82391E-05 | 1.80608E-06 | -7.24136E-08 | 1.10909E-09 |
| 11 | 0 | 2.31017E-04 | -1.92835E-05 | 1.9698E-06 | -8.1202E-08 | 1.27666E-09 |
| 13 | 0 | 1.50347E-04 | 3.14989E-07 | -1.39892E-08 | 3.07386E-10 | 1.62652E-12 |
| 14 | 0 | 4.08616E-05 | -9.78541E-08 | -2.70206E-09 | -3.20809E-10 | 6.5641E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 72.598 | mm | 0.29 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 135.289 | mm | 0.541 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.27 | mm | 0.0411 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.99 | mm | 0.128 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.16 | mm | 0.281 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
