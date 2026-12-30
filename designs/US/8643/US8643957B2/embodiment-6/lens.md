# Miniature camera lens, 6 elements, 3.14 mm, f/2.25

- lens: US8643957B2/embodiment-6
- source: US8643957B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.14
- f_number: 2.25
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
6 elements and 12 aspheric surfaces. The focal length is 3.14 mm at f/2.25, with a half field of
41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.074 | air | stop |
| 2 | 2.306 | 0.421 | 1.592 / 68.4 | element 1, asphere |
| 3 | 10.256 | 0.1 | air | asphere |
| 4 | 9.118 | 0.213 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.961 | 0.168 | air | asphere |
| 6 | 3.789 | 0.494 | 1.544 / 55.9 | element 3, asphere |
| 7 | -11.438 | 0.32 | air | asphere |
| 8 | -0.789 | 0.211 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.394 | 0.065 | air | asphere |
| 10 | 4.941 | 0.806 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.022 | 0.086 | air | asphere |
| 12 | 2.508 | 0.427 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.723 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.274 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.504 | -5.7619E-03 | 2.49E-01 | -1.144E+00 | 1.157E+00 | 2.0282E+00 | -3.6199E+00 |
| 3 | 0.61588 | -4.9819E-02 | -3.4447E-02 | 3.7188E-01 | -1.2682E+00 | 6.6948E-01 | -3.4242E-01 |
| 4 | -1 | -1.5825E-01 | 5.431E-01 | -1.1755E+00 | 1.1051E+00 | 1.4439E-02 | -1.9141E+00 |
| 5 | -1 | -2.6246E-01 | 3.7353E-01 | -2.8159E-01 | 4.31E-03 | -2.7815E-01 | 1.1117E-01 |
| 6 | -13.472 | -1.9123E-01 | -2.662E-02 | 9.5638E-02 | -1.4145E-01 | -1.1048E-01 | 1.2588E-01 |
| 7 | 1 | -4.272E-02 | -1.7326E-01 | 4.1009E-02 | -5.3248E-03 | 3.2409E-03 | 2.3096E-03 |
| 8 | -1.728 | 3.5773E-01 | -8.8051E-01 | 1.1299E+00 | -9.2787E-01 | 5.9347E-01 | -1.9935E-01 |
| 9 | -3.1098 | 1.3623E-01 | -2.7263E-01 | 3.3128E-01 | -2.4293E-01 | 1.2987E-01 | -3.2818E-02 |
| 10 | 0.5813 | -1.6078E-01 | 1.6178E-01 | -9.4729E-02 | 1.4923E-02 | 9.6506E-04 | -1.9584E-04 |
| 11 | -5.5425 | -7.2622E-02 | -8.8509E-03 | 1.0505E-01 | -8.5653E-02 | 2.6145E-02 | -2.6385E-03 |
| 12 | -24.635 | -1.357E-01 | 3.4682E-02 | -5.8503E-03 | 6.779E-04 | 2.1275E-04 | -4.7343E-05 |
| 13 | -4.5089 | -8.0109E-02 | 2.447E-02 | -6.2542E-03 | 1.1022E-03 | -1.2116E-04 | 6.0335E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.14 | mm | 0.0126 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
