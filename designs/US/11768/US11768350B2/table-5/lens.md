# Miniature camera lens, 4 elements, 9.7 mm, f/2.8

- lens: US11768350B2/table-5
- source: US11768350B2
- example: Table 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.7
- f_number: 2.8
- half_field_deg: 11.66
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and portable electronic device". It has 4 elements and 8 aspheric surfaces. The patent prints
no focal length; the table gives 9.705 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.23095 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 2 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 3 | infinity | 1.1326 | air |  |
| 4 | 2.509 | 1.6106 | 1.535 / 56 | element 1, asphere |
| 5 | -9.5162 | 0.058 | air | asphere |
| 6 | -76.5761 | 0.6294 | 1.615 / 25.9 | element 2, asphere |
| 7 | 1.9524 | 0.4619 | air | asphere |
| 8 | 13.3463 | 0.95 | 1.6714 / 19.2 | element 3, asphere |
| 9 | -9.8419 | 0.1038 | air | asphere |
| 10 | 5.3395 | 0.95 | 1.615 / 25.9 | element 4, asphere |
| 11 | 3.7017 | 3.4487 | air | asphere |
| 12 | infinity | 0.2427 | 1.5441 / 56 |  |
| 13 | infinity | 1.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.107 | 0.00154 | -0.000833 | 0.00221 | -0.00324 | 0.00222 | -0.000745 | 8.06e-05 | 1.55e-05 | -3.59e-06 |
| 5 | 31 | 0.0142 | -0.00304 | -0.00701 | 0.0187 | -0.0185 | 0.0128 | -0.00617 | 0.00161 | -0.000164 |
| 6 | 99 | -0.0437 | 0.0244 | -0.00228 | 0.000248 | 0.000471 | -0.000427 | -0.000142 | -2.62e-05 | 3.81e-05 |
| 7 | 0.0935 | -0.0861 | 0.0572 | -0.00778 | 0.00585 | -0.00138 | 0.00282 | -0.00657 | 0.00279 | 9.36e-14 |
| 8 | 76.2 | 7.89e-05 | -0.00208 | 0.0272 | -0.0167 | 0.00439 |  |  |  |  |
| 9 | 3.19 | 0.0207 | -0.0042 | -0.00499 | 0.0226 | -0.00948 | -0.00856 | 0.00659 | 2.03e-15 | 1.11e-15 |
| 10 | 1.09 | -0.0166 | -0.0096 | 0.00446 | 0.00616 | -0.00513 | 0.00176 | 0.000333 |  |  |
| 11 | 2.43 | -0.0346 | -0.00509 | 0.0143 | -0.0207 | 0.0158 | -0.00442 | 2.48e-12 | -2.91e-15 | 1.77e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.7 | mm | 0.039 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.07 | mm | 0.19 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- The patent says only that the stop is between the second and the third lens. The middle of that
  space is taken.
