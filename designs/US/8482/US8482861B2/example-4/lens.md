# Zoom lens, 8 elements, 3.71 to 14.13 mm, f/2.88 to 5.77

- lens: US8482861B2/example-4
- source: US8482861B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 14.13
- f_number: 2.88 to 5.77
- half_field_deg: 46.3 to 15.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 8 elements and 6 aspheric surfaces. The focal length is 3.71 to 14.13 mm at
f/2.88 to 5.77, with a half field of 46.3 to 15.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.88 | 46.3 | 17.38 | 2 | 1.5 | 2.6 |
| 2 | 8.98 | 4.28 | 23.36 | 3.96 | 3.94 | 3.83 | 4.06 |
| 3 | 14.13 | 5.77 | 15.36 | 0.9 | 6.1 | 7.24 | 4.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.466 | 1.05 | 1.864 / 40.6 | element 1 |
| 2 | 5.44 | 2.88 | air | asphere |
| 3 | 14.709 | 1.5 | 2.14352 / 17.8 | element 2, asphere |
| 4 | 27.425 | d4 | air |  |
| 5 | 4.618 | 1.56 | 1.73077 / 40.5 | element 3, asphere, stop |
| 6 | 17.334 | 0.3 | air |  |
| 7 | 9.369 | 0.8 | 1.84666 / 23.8 | element 4 |
| 8 | 3.609 | 0.3 | air |  |
| 9 | 5.716 | 1.03 | 1.59201 / 67 | element 5, asphere |
| 10 | -19.24 | d10 | air |  |
| 11 | 446.813 | 0.8 | 1.68893 / 31.1 | element 6 |
| 12 | 10.425 | d12 | air | asphere |
| 13 | 26.911 | 1.8 | 1.7725 / 49.6 | element 7, asphere |
| 14 | -12.058 | 0.6 | 1.69895 / 30.1 | element 8 |
| 15 | -15.67 | d15 | air |  |
| 16 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.62 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.46073 | 5.74124E-04 | 5.48212E-06 | -1.34323E-07 | 3.23343E-09 |
| 3 | -1.07357 | 8.16609E-05 | 2.25689E-06 | -4.23622E-08 | 1.25421E-09 |
| 5 | -0.145216 | -4.05052E-04 | -6.18216E-06 | -2.26778E-06 | 4.37029E-08 |
| 9 | 0 | 1.42078E-04 | 1.50416E-04 | -3.82692E-05 | 7.60454E-06 |
| 12 | 0 | 7.54748E-04 | -4.37354E-05 | 5.4861E-06 | -4.29401E-07 |
| 13 | 0 | -5.13982E-05 | 6.60773E-06 | -3.18319E-07 | 4.87274E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.48 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.98 | mm | 0.0359 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48 | mm | 0.008 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 14.13 | mm | 0.0565 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.48 | mm | 0.00707 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it belongs to the second lens unit. The printed entrance pupil position
  (6.70, 4.41, 3.34 mm behind the first surface) puts it at surface 5 at all three positions.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
