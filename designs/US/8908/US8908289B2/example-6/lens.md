# Miniature camera lens, 5 elements, 4.456 mm, f/2.27

- lens: US8908289B2/example-6
- source: US8908289B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.456
- f_number: 2.27
- half_field_deg: 27.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.456 mm at
f/2.27, with a half field of 27.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.8522 | 0.505 | 1.6317 / 23.3 | element 1, asphere |
| 2 | -12.9913 | 0.1 | air | asphere |
| 3 | 1.8384 | 1.243 | 1.5691 / 57.9 | element 2, asphere |
| 4 | -13.5572 | -0.014 | air | asphere |
| 5 | infinity | 0.787 | air | stop |
| 6 | -1.9869 | 0.57 | 1.6317 / 23.3 | element 3, asphere |
| 7 | -5.6552 | 0.336 | air | asphere |
| 8 | 2.7081 | 0.748 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 46.5321 | 0.568 | air | asphere |
| 10 | -8.3124 | 0.43 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 2.948 | 0.505 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.066 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.6073705 | 0 | 2.287208E-02 | 0 | -1.697951E-03 | 0 | 9.474472E-05 | 0 |
| 2 | -1.1905279 | 0 | 2.710676E-02 | 0 | 2.892146E-03 | 0 | -3.745882E-04 | 0 |
| 3 | 0 | -2.634395E-03 | 8.648176E-04 | -5.381809E-03 | 3.34594E-03 | 2.770392E-03 | -5.397687E-03 | 1.81573E-04 |
| 4 | 0 | -3.303328E-03 | -4.86944E-03 | -6.573862E-03 | 5.24089E-03 | 3.462952E-03 | 1.397841E-03 | -3.206194E-06 |
| 6 | -0.94207818 | 0 | -3.275703E-02 | 0 | 8.160726E-02 | 0 | -3.83846E-02 | 0 |
| 7 | -0.7868851 | 0 | -8.834143E-02 | 0 | 1.475965E-01 | 0 | -1.08228E-01 | 0 |
| 8 | -0.3887392 | 0 | -1.26809E-01 | 0 | 7.265906E-02 | 0 | -3.912788E-02 | 0 |
| 9 | -0.7277978 | 0 | -2.718637E-02 | 0 | -1.636768E-02 | 0 | 1.571206E-02 | 0 |
| 10 | -35.92171 | 0 | -1.63484E-01 | 0 | 4.865499E-02 | 0 | -2.541647E-03 | 0 |
| 11 | -26.67483 | 0 | -7.268591E-02 | 0 | 1.315563E-02 | 0 | -8.132254E-04 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -6.644061E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -2.487374E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 5.910674E-03 | -4.10992E-04 | -3.516904E-03 | 6.986981E-06 | 9.771793E-04 | 1.143891E-04 | -7.726584E-05 |
| 4 | 4.960859E-04 | 1.486206E-03 | 8.707457E-04 | -1.790178E-04 | -1.133289E-03 | -1.708515E-03 | 0 |
| 6 | -3.016886E-02 | 0 | 2.373142E-03 | 0 | 4.850461E-02 | 0 | -2.685843E-02 |
| 7 | 6.920765E-02 | 0 | -2.555822E-02 | 0 | -2.783606E-03 | 0 | 4.240195E-03 |
| 8 | 1.00362E-02 | 0 | 1.426221E-03 | 0 | -2.268674E-03 | 0 | 5.194271E-04 |
| 9 | -4.224071E-03 | 0 | -1.288271E-03 | 0 | 8.261258E-04 | 0 | -1.204588E-04 |
| 10 | -1.344589E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -1.556173E-04 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.456 | mm | 0.0178 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
