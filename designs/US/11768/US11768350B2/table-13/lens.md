# Miniature camera lens, 4 elements, 9.5 mm, f/2.8

- lens: US11768350B2/table-13
- source: US11768350B2
- example: Table 13, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.5
- f_number: 2.8
- half_field_deg: 11.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and portable electronic device". It has 4 elements and 8 aspheric surfaces. The patent prints
no focal length; the table gives 9.507 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.19825 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.544 | 1.6349 / 23.9 |  |
| 2 | infinity | 1.544 | 1.6349 / 23.9 |  |
| 3 | infinity | 1.1194 | air |  |
| 4 | 3 | 1.4 | 1.535 / 56 | element 1, asphere |
| 5 | -8.8982 | 0.1481 | air | asphere |
| 6 | -250 | 0.6926 | 1.615 / 25.9 | element 2, asphere |
| 7 | 2.6655 | 0.3965 | air | asphere |
| 8 | -6.9257 | 0.9734 | 1.6714 / 19.2 | element 3, asphere |
| 9 | -9.1355 | 0.04 | air | asphere |
| 10 | 2.1 | 0.7968 | 1.615 / 25.9 | element 4, asphere |
| 11 | 2.4196 | 4.0062 | air | asphere |
| 12 | infinity | 0.21 | 1.5441 / 56 |  |
| 13 | infinity | 1.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.18 | 0.00133 | -0.0012 | 0.00144 | -0.00172 | 0.000906 | -0.000235 | 2.32e-05 |
| 5 | 25.1 | 0.0182 | -0.00552 | 0.000708 | 0.000584 | 7.92e-05 | -0.000236 | 6.13e-05 |
| 6 | 99 | -0.0321 | 0.0143 | -0.00197 | -0.000448 | 0.000123 | -5.25e-05 | 3.04e-05 |
| 7 | -0.391 | -0.066 | 0.0387 | -0.012 | -0.000544 | -0.00221 | 0.00126 |  |
| 8 | -52.1 | 0.0471 | -0.0266 | 0.0138 | -0.00776 | -0.000438 | 0.000855 | 1.1e-05 |
| 9 | -72.8 | -0.0108 | -0.00208 | -0.00587 | 0.00623 | -0.00248 | 7.56e-05 | 9.39e-05 |
| 10 | 0.426 | -0.112 | -0.00372 | -0.00678 | 0.00826 | -0.00312 | 2.47e-05 | 5.47e-13 |
| 11 | 0.509 | -0.0667 | -0.0163 | 0.0155 | -0.00531 | 0.000172 | 0.000152 | 6.41e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.5 | mm | 0.038 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.16 | mm | 0.19 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- The patent says only that the stop is between the second and the third lens. The middle of that
  space is taken.
