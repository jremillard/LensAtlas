# Miniature camera lens, 6 elements, 4.829 mm, f/1.84

- lens: US11474328B2/embodiment-4
- source: US11474328B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 1.84
- half_field_deg: 39.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.78 mm at f/1.84, with a
half field of 39.73 degrees.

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
- Half field: 39.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.549 | air | stop |
| 2 | 1.753 | 0.878 | 1.54 / 56 | element 1, asphere |
| 3 | 8.813 | 0.049 | air | asphere |
| 4 | 11.932 | 0.242 | 1.67 / 19.24 | element 2, asphere |
| 5 | 3.938 | 0.363 | air | asphere |
| 6 | 487.503 | 0.231 | 1.67 / 19.24 | element 3, asphere |
| 7 | -1393.791 | 0.374 | air | asphere |
| 8 | 6.198 | 0.367 | 1.54 / 56 | element 4, asphere |
| 9 | 3.465 | 0.29 | air | asphere |
| 10 | 7.858 | 0.574 | 1.54 / 56 | element 5, asphere |
| 11 | -2.207 | 0.755 | air | asphere |
| 12 | -1.87 | 0.429 | 1.54 / 56 | element 6, asphere |
| 13 | 8.13 | 0.308 | air | asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 |  |
| 15 | infinity | 0.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.7508 | 1.975E-02 | -6.584E-03 | 3.355E-02 | -4.903E-02 | 3.713E-02 | -1.345E-02 | 1.55E-03 |
| 3 | 47.57 | -1.382E-01 | 2.906E-01 | -4.689E-01 | 5.269E-01 | -3.927E-01 | 1.669E-01 | -3.077E-02 |
| 4 | 97.61 | -1.509E-01 | 3.998E-01 | -6.904E-01 | 8.591E-01 | -7.022E-01 | 3.281E-01 | -6.526E-02 |
| 5 | -20.58 | -1.441E-02 | 2.678E-01 | -6.633E-01 | 1.09E+00 | -1.094E+00 | 6.014E-01 | -1.372E-01 |
| 6 | 58.15 | -1.277E-01 | 1.112E-01 | -2.879E-01 | 3.966E-01 | -3.875E-01 | 2.187E-01 | -4.839E-02 |
| 7 | 86.08 | -1.394E-01 | 1.688E-01 | -3.262E-01 | 3.818E-01 | -2.736E-01 | 1.078E-01 | -1.316E-02 |
| 8 | -31.27 | -1.949E-01 | 1.735E-01 | -1.233E-01 | 4.752E-02 | -5.036E-03 | -1.193E-03 | 2.143E-04 |
| 9 | -9.074 | -1.86E-01 | 9.769E-02 | -4.182E-02 | 1.426E-03 | 6.749E-03 | -2.138E-03 | 1.898E-04 |
| 10 | 0.1834 | -1.229E-02 | -2.359E-02 | 1.95E-02 | -1.328E-02 | 3.371E-03 | -2.68E-04 | 7.004E-07 |
| 11 | -4.641 | 3.373E-02 | -1.555E-02 | 2.061E-02 | -1.712E-02 | 5.96E-03 | -9.361E-04 | 5.541E-05 |
| 12 | -0.6629 | 5.285E-02 | -3.467E-02 | 1.56E-02 | -3.376E-03 | 3.949E-04 | -2.427E-05 | 6.227E-07 |
| 13 | -92.22 | -1.235E-02 | -2.999E-03 | 1.39E-03 | -2.984E-04 | 3.432E-05 | -1.929E-06 | 4.138E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0814 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 4.845 mm, 1.4 % above the printed 4.78 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
