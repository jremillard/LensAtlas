# Miniature camera lens, 6 elements, 3.91 mm, f/2.1

- lens: US8724237B2/embodiment-8
- source: US8724237B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 2.1
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.91 mm at f/2.1, with a
half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.162 | 0.368 | 1.535 / 56.3 | element 1, asphere |
| 2 | 3.702 | 0.028 | air | asphere |
| 3 | infinity | 0.084 | air | stop |
| 4 | 2.512 | 0.574 | 1.535 / 56.3 | element 2, asphere |
| 5 | -8.092 | 0.141 | air | asphere |
| 6 | -2.327 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 7 | -11.733 | 0.127 | air | asphere |
| 8 | 1.969 | 0.272 | 1.535 / 56.3 | element 4, asphere |
| 9 | 3.377 | 0.501 | air | asphere |
| 10 | -1.806 | 0.697 | 1.514 / 56.8 | element 5, asphere |
| 11 | -0.984 | 0.119 | air | asphere |
| 12 | 4.294 | 0.815 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.118 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.577 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -16.433 | -1.2564E-03 | -2.8934E-02 | 4.916E-03 | -1.4817E-02 | 1.8332E-02 | -2.6287E-03 | 0 |
| 2 | -21.638 | -2.0448E-01 | 7.8371E-02 | 4.1972E-02 | -6.2142E-02 | 4.0913E-02 | -3.8068E-03 | 6.5294E-05 |
| 4 | -11.139 | -1.4226E-01 | -3.6083E-02 | 1.3199E-01 | -5.543E-02 | 9.4418E-04 | -6.1617E-03 | -3.5448E-04 |
| 5 | 3 | -6.6548E-02 | -2.4143E-01 | 4.0654E-01 | -3.5122E-01 | 1.5243E-01 | -3.0333E-02 | -3.8793E-04 |
| 6 | -20.861 | 2.0128E-04 | -9.0314E-02 | 1.3358E-01 | -1.3493E-01 | 4.7762E-02 | 2.3146E-03 | 2.7762E-04 |
| 7 | -30 | 1.7958E-02 | 1.1724E-01 | -2.3933E-01 | 1.8457E-01 | -7.6947E-02 | 1.6113E-02 | 1.9036E-07 |
| 8 | -12.794 | -8.1229E-02 | 1.307E-03 | -4.3926E-02 | -1.7818E-02 | 4.6462E-02 | -1.3866E-02 | 0 |
| 9 | -0.024886 | -5.3882E-02 | -5.2392E-02 | 3.0304E-02 | -2.3647E-02 | 1.8895E-02 | -5.4103E-03 | 0 |
| 10 | -5.2509 | 2.4521E-03 | -2.9928E-02 | -1.1122E-02 | 4.3561E-02 | -2.6949E-02 | 6.2898E-03 | -3.5448E-04 |
| 11 | -3.0407 | -9.7991E-02 | 3.3761E-02 | -4.0583E-02 | 3.6269E-02 | -1.618E-02 | 4.294E-03 | -3.8793E-04 |
| 12 | -1 | -7.2744E-02 | -6.3693E-02 | 8.4935E-02 | -5.1562E-02 | 1.7897E-02 | -3.4332E-03 | 2.7762E-04 |
| 13 | -4.9267 | -5.3904E-02 | 1.5266E-02 | -3.0991E-03 | 2.9777E-04 | 7.3983E-07 | -3.0031E-06 | 1.9036E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
