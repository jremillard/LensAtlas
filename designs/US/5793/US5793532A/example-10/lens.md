# Zoom lens, 5 elements, 25 to 60 mm, f/4.65 to 8.07

- lens: US5793532A/example-10
- source: US5793532A
- example: Example 10, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25 to 60
- f_number: 4.65 to 8.07
- half_field_deg: 34.7 to 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 5 elements and 4
aspheric surfaces. The focal length is 25 to 60 mm at f/4.65 to 8.07, with a half field of 34.7 to
15.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d5 | d8 | d10 |
|---|---|---|---|---|---|---|---|
| 1 | 25 | 4.65 | 34.7 | 11.901 | 0.4827 | 15.8745 | 6.496283 |
| 2 | 38.6 | 6 | 24.4 | 9.0591 | 1.6529 | 11.6577 | 19.973039 |
| 3 | 60 | 8.07 | 15.9 | 2.9886 | 2.3103 | 11.292 | 32.344807 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.9215 | 1.32 | 1.72916 / 54.68 | element 1 |
| 2 | 40.0853 | d2 | air | asphere |
| 3 | 13.1926 | 6.109 | 1.5927 / 35.29 | element 2 |
| 4 | -13.3895 | 1.25 | 1.84666 / 23.78 | element 3 |
| 5 | 24.063 | d5 | air | asphere |
| 6 | 17.3046 | 2.439 | 1.60342 / 38.01 | element 4 |
| 7 | -15.5325 | 0.8 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -9.9493 | 1.8 | 1.72916 / 54.68 | element 5, asphere |
| 10 | -35.8457 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.0225E-05 | 3.4398E-08 | 5.2468E-10 | 5.367E-12 |
| 5 | 0 | 1.0464E-04 | 1.762E-07 | 4.1271E-08 | -1.1513E-09 |
| 7 | 0 | 9.5017E-06 | -1.7549E-06 | 1.0616E-07 | -2.0023E-09 |
| 9 | 0 | -1.1953E-05 | -2.504E-06 | 5.5466E-08 | -5.5018E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 38.6 | mm | 0.154 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
