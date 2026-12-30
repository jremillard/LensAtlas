# Miniature camera lens, 4 elements, 9.7 mm, f/2.8

- lens: US11768350B2/table-1
- source: US11768350B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.7
- f_number: 2.8
- half_field_deg: 11.74
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and portable electronic device". It has 4 elements and 8 aspheric surfaces. The patent prints
no focal length; the table gives 9.703 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.19095 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 2 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 3 | infinity | 1.1326 | air |  |
| 4 | 2.6732 | 1.65 | 1.535 / 56 | element 1, asphere |
| 5 | -9.9574 | 0.0553 | air | asphere |
| 6 | -28.9155 | 0.6289 | 1.615 / 25.9 | element 2, asphere |
| 7 | 1.9134 | 0.3819 | air | asphere |
| 8 | 5.9194 | 0.95 | 1.6714 / 19.2 | element 3, asphere |
| 9 | 8.1097 | 0.15 | air | asphere |
| 10 | 1.9845 | 0.6587 | 1.615 / 25.9 | element 4, asphere |
| 11 | 2.687 | 3.9966 | air | asphere |
| 12 | infinity | 0.2427 | 1.5441 / 56 |  |
| 13 | infinity | 1.0502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.177 | 0.000825 | -0.00128 | 0.00218 | -0.00325 | 0.00221 | -0.000747 | 8.08e-05 | 1.58e-05 | -3.64e-06 |
| 5 | 35.3 | 0.0127 | -0.00392 | -0.0065 | 0.0188 | -0.0185 | 0.0127 | -0.00617 | 0.00162 | -0.000164 |
| 6 | 50.6 | -0.0385 | 0.0252 | -0.00305 | 0.000311 | 0.000692 | -0.000371 | -0.00018 | -4.14e-05 | 4.13e-05 |
| 7 | 0.295 | -0.0733 | 0.0457 | -0.0121 | 0.0072 | -0.00218 | 0.00282 | -0.00657 | 0.00279 | 9.37e-14 |
| 8 | 19.5 | 0.0311 | -0.0267 | 0.0269 | -0.0151 | 0.00185 |  |  |  |  |
| 9 | 31.3 | 0.0191 | -0.00447 | -0.00641 | 0.0183 | -0.00951 | -0.00856 | 0.00659 | 2.47e-15 | 1.22e-15 |
| 10 | -1.91 | -0.023 | 0.00509 | -0.000891 | 0.00456 | -0.00512 | 0.00176 | 0.000333 |  |  |
| 11 | 1.97 | -0.0477 | -0.006 | 0.0132 | -0.0211 | 0.0158 | -0.00442 | 2.49e-12 | -2.12e-15 | 1.89e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.7 | mm | 0.039 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.0502 | mm | 0.19 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- The patent says only that the stop is between the second and the third lens. The middle of that
  space is taken.
