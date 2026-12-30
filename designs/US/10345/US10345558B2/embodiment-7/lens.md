# Miniature camera lens, 6 elements, 3.746 mm, f/2.2

- lens: US10345558B2/embodiment-7
- source: US10345558B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.746
- f_number: 2.2
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.746 mm at f/2.2, with a
half field of 37.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.242 | air | stop |
| 2 | 1.675 | 0.485 | 1.525 / 56 | element 1, asphere |
| 3 | -17.683 | 0.043 | air | asphere |
| 4 | 3.297 | 0.25 | 1.582 / 30.2 | element 2, asphere |
| 5 | 1.48 | 0.345 | air | asphere |
| 6 | -9.539 | 0.341 | 1.525 / 56 | element 3, asphere |
| 7 | -4.565 | 0.124 | air | asphere |
| 8 | -6.905 | 0.298 | 1.525 / 56 | element 4, asphere |
| 9 | -6.126 | 0.152 | air | asphere |
| 10 | -1.687 | 0.366 | 1.582 / 30.2 | element 5, asphere |
| 11 | -1.737 | 0.03 | air | asphere |
| 12 | 2.208 | 0.7 | 1.525 / 56 | element 6, asphere |
| 13 | 2.443 | 0.293 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.235 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.054349 | 9.3259E-03 | 2.1558E-02 | -4.0083E-02 | -2.7251E-03 | 1.0824E-01 | -8.2026E-02 | 0 |
| 3 | 0 | -2.8924E-02 | 1.4608E-01 | -1.6141E-01 | 2.7828E-02 | 8.5022E-02 | -5.7722E-02 | 0 |
| 4 | -55.598 | -6.6511E-02 | 7.895E-02 | 4.3135E-02 | -1.7977E-01 | 7.0372E-02 | 2.7766E-02 | 0 |
| 5 | -5.6637 | -2.0194E-04 | 1.7938E-02 | 1.6512E-01 | -2.8668E-01 | 1.8241E-01 | -1.8931E-02 | 0 |
| 6 | 0 | -1.036E-02 | -4.4289E-02 | -7.8061E-05 | 6.3853E-02 | 3.4075E-03 | -6.5592E-04 | 0 |
| 7 | -39.945 | -4.5505E-02 | -7.4026E-02 | 1.8249E-02 | 2.8233E-03 | 2.182E-02 | 5.8173E-03 | 0 |
| 8 | 0 | -1.0159E-01 | -1.0415E-01 | 6.3645E-02 | -4.4925E-02 | 3.2249E-02 | 6.7027E-02 | -4.887E-02 |
| 9 | 12.609 | -1.5176E-01 | -2.0699E-02 | 2.7091E-02 | 3.0812E-02 | -1.2096E-02 | -1.0896E-03 | 7.1146E-04 |
| 10 | -12.014 | -7.2091E-02 | -3.8963E-02 | 9.7073E-02 | -4.6435E-02 | -4.7437E-04 | 4.1157E-03 | -3.0628E-03 |
| 11 | -0.36993 | 6.9556E-02 | -5.0252E-02 | 2.7575E-02 | 9.287E-03 | -4.3867E-03 | -3.6441E-03 | 1.2403E-03 |
| 12 | -4.1762 | -1.7384E-01 | 9.1151E-02 | -6.5923E-02 | 3.852E-02 | -1.222E-02 | 1.9079E-03 | -1.1519E-04 |
| 13 | -3.7785 | -8.8054E-02 | 2.9744E-02 | -1.356E-02 | 4.4657E-03 | -9.0854E-04 | 1.0185E-04 | -4.6868E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.746 | mm | 0.015 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 8 to 13 were missing or had been read wrongly.
