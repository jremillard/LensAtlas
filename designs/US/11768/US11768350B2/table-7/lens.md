# Miniature camera lens, 4 elements, 9.71 mm, f/2.8

- lens: US11768350B2/table-7
- source: US11768350B2
- example: Table 7, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.71
- f_number: 2.8
- half_field_deg: 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and portable electronic device". It has 4 elements and 8 aspheric surfaces. The patent prints
no focal length; the table gives 9.715 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2525 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 2 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 3 | infinity | 1.1326 | air |  |
| 4 | 2.5066 | 1.5952 | 1.535 / 56 | element 1, asphere |
| 5 | -9.3886 | 0.0527 | air | asphere |
| 6 | -133.027 | 0.62 | 1.615 / 25.9 | element 2, asphere |
| 7 | 2.2079 | 0.505 | air | asphere |
| 8 | -81.2138 | 0.95 | 1.6714 / 19.2 | element 3, asphere |
| 9 | -4.7524 | 0.1167 | air | asphere |
| 10 | 13.6238 | 0.95 | 1.615 / 25.9 | element 4, asphere |
| 11 | 4.1499 | 3.4015 | air | asphere |
| 12 | infinity | 0.2427 | 1.5441 / 56 |  |
| 13 | infinity | 1.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.0902 | 0.00198 | -0.000807 | 0.00219 | -0.00324 | 0.00222 | -0.000745 | 8.05e-05 | 1.55e-05 | -3.59e-06 |
| 5 | 31.5 | 0.0146 | -0.00289 | -0.00704 | 0.0187 | -0.0185 | 0.0128 | -0.00616 | 0.00161 | -0.000164 |
| 6 | -99 | -0.0442 | 0.0242 | -0.0022 | 0.000269 | 0.000462 | -0.000433 | -0.000143 | -2.53e-05 | 3.86e-05 |
| 7 | 0.187 | -0.0836 | 0.0582 | -0.00918 | 0.00594 | -0.000398 | 0.00282 | -0.00657 | 0.00279 | 9.36e-14 |
| 8 | 99 | -0.00091 | 0.00159 | 0.0278 | -0.0172 | 0.00523 |  |  |  |  |
| 9 | 2.02 | 0.0217 | -0.00488 | -0.00505 | 0.0238 | -0.00948 | -0.00856 | 0.00659 | 1.99e-15 | 1.11e-15 |
| 10 | -63 | -0.0198 | -0.012 | 0.00507 | 0.00711 | -0.00513 | 0.00176 | 0.000333 |  |  |
| 11 | 1.22 | -0.0385 | -0.00255 | 0.0152 | -0.0213 | 0.0158 | -0.00442 | 2.48e-12 | -2.92e-15 | 1.77e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.71 | mm | 0.039 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.07 | mm | 0.19 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- The patent says only that the stop is between the second and the third lens. The middle of that
  space is taken.
