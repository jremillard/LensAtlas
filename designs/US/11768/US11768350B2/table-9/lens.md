# Miniature camera lens, 4 elements, 9.71 mm, f/2.8

- lens: US11768350B2/table-9
- source: US11768350B2
- example: Table 9, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.71
- f_number: 2.8
- half_field_deg: 11.68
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
- Stop: 0.28845 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.68 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 2 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 3 | infinity | 1.1326 | air |  |
| 4 | 2.5079 | 1.5845 | 1.535 / 56 | element 1, asphere |
| 5 | -9.1988 | 0.0461 | air | asphere |
| 6 | -118.74 | 0.62 | 1.615 / 25.9 | element 2, asphere |
| 7 | 2.744 | 0.5769 | air | asphere |
| 8 | -7.5014 | 0.95 | 1.6714 / 19.2 | element 3, asphere |
| 9 | -2.9061 | 0.1276 | air | asphere |
| 10 | -9.9496 | 0.95 | 1.615 / 25.9 | element 4, asphere |
| 11 | 6.1682 | 3.3503 | air | asphere |
| 12 | infinity | 0.2427 | 1.5441 / 56 |  |
| 13 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.0701 | 0.00241 | -0.000718 | 0.00215 | -0.00324 | 0.00222 | -0.000745 | 8.04e-05 | 1.54e-05 | -3.6e-06 |
| 5 | 31.7 | 0.0145 | -0.00267 | -0.00714 | 0.0187 | -0.0185 | 0.0128 | -0.00616 | 0.00162 | -0.000163 |
| 6 | -99 | -0.0443 | 0.0239 | -0.002 | 0.000362 | 0.000464 | -0.000446 | -0.00015 | -2.55e-05 | 4.07e-05 |
| 7 | 0.241 | -0.0839 | 0.0598 | -0.0109 | 0.00546 | 0.00112 | 0.00282 | -0.00657 | 0.00279 | 9.36e-14 |
| 8 | 15.8 | -0.00791 | 0.00971 | 0.0276 | -0.0194 | 0.00666 |  |  |  |  |
| 9 | 1.29 | 0.0284 | -0.00715 | -0.00368 | 0.0227 | -0.00948 | -0.00856 | 0.00659 | 1.81e-15 | 1.09e-15 |
| 10 | 28 | -0.0269 | -0.0159 | 0.00199 | 0.00855 | -0.00513 | 0.00176 | 0.000333 |  |  |
| 11 | 0.0909 | -0.0416 | 0.000908 | 0.0132 | -0.0208 | 0.0158 | -0.00442 | 2.48e-12 | -2.93e-15 | 1.76e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.71 | mm | 0.039 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.05 | mm | 0.19 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- The patent says only that the stop is between the second and the third lens. The middle of that
  space is taken.
