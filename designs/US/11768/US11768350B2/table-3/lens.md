# Miniature camera lens, 4 elements, 9.7 mm, f/2.8

- lens: US11768350B2/table-3
- source: US11768350B2
- example: Table 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.7
- f_number: 2.8
- half_field_deg: 11.67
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
- Stop: 0.21835 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.67 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 2 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 3 | infinity | 1.1326 | air |  |
| 4 | 2.5334 | 1.6158 | 1.535 / 56 | element 1, asphere |
| 5 | -9.5126 | 0.0488 | air | asphere |
| 6 | -93.4595 | 0.6275 | 1.615 / 25.9 | element 2, asphere |
| 7 | 1.8544 | 0.4367 | air | asphere |
| 8 | 8.4131 | 0.95 | 1.6714 / 19.2 | element 3, asphere |
| 9 | -27.9766 | 0.15 | air | asphere |
| 10 | 4.0165 | 0.95 | 1.615 / 25.9 | element 4, asphere |
| 11 | 3.5824 | 3.483 | air | asphere |
| 12 | infinity | 0.2427 | 1.5441 / 56 |  |
| 13 | infinity | 1.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.128 | 0.00123 | -0.000908 | 0.00218 | -0.00325 | 0.00222 | -0.000745 | 8.07e-05 | 1.56e-05 | -3.62e-06 |
| 5 | 30.7 | 0.0136 | -0.00322 | -0.0069 | 0.0188 | -0.0185 | 0.0128 | -0.00617 | 0.00161 | -0.000164 |
| 6 | -16.9 | -0.0432 | 0.0245 | -0.00247 | 0.00025 | 0.000528 | -0.0004 | -0.000143 | -3.27e-05 | 3.78e-05 |
| 7 | 0.0833 | -0.0854 | 0.0541 | -0.00848 | 0.00501 | -0.000814 | 0.00282 | -0.00657 | 0.00279 | 9.37e-14 |
| 8 | 39.7 | 0.00103 | -0.00808 | 0.0264 | -0.0154 | 0.00328 |  |  |  |  |
| 9 | 91 | 0.0199 | -0.00222 | -0.00272 | 0.0212 | -0.00948 | -0.00856 | 0.00659 | 2.77e-15 | 1.25e-15 |
| 10 | 0.509 | -0.0165 | -0.00641 | 0.00832 | 0.00336 | -0.00513 | 0.00176 | 0.000333 |  |  |
| 11 | 2.71 | -0.0305 | -0.00701 | 0.0162 | -0.0214 | 0.0158 | -0.00442 | 2.49e-12 | -2.1e-15 | 1.92e-15 |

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
