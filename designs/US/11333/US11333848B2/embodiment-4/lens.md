# Miniature camera lens, 4 elements, 3.64 mm, f/2.27

- lens: US11333848B2/embodiment-4
- source: US11333848B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.27
- half_field_deg: 38.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece optical lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.59 mm at f/2.27, with a
half field of 38.73 degrees.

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
- Half field: 38.735 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.213 | air | stop |
| 2 | 1.384 | 0.723 | 1.54 / 56 | element 1, asphere |
| 3 | 47.521 | 0.079 | air | asphere |
| 4 | -6.245 | 0.259 | 1.66 / 20.37 | element 2, asphere |
| 5 | 26.381 | 0.446 | air | asphere |
| 6 | -2.577 | 1.05 | 1.54 / 56 | element 3, asphere |
| 7 | -1.029 | 0.388 | air | asphere |
| 8 | -2.914 | 0.357 | 1.54 / 56 | element 4, asphere |
| 9 | 1.799 | 0.174 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 |  |
| 11 | infinity | 0.634 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1704 | 4.2204E-02 | 3.8644E-02 | -1.1125E-01 | 1.5419E-01 | -1.3755E-01 | -8.8808E-03 | -3.5868E-03 |
| 3 | -64.003 | 1.6103E-02 | -1.6692E-01 | -5.4346E-01 | 1.1569E+00 | -6.6393E-01 | -1.7497E-02 | -3.3789E-02 |
| 4 | 46.633 | 2.029E-01 | -2.657E-01 | -2.6034E-01 | 8.7919E-01 | -4.6827E-01 | 4.3395E-02 | -1.1023E-02 |
| 5 | 200.08 | 2.2834E-01 | -1.0329E-01 | -8.1741E-02 | 6.7226E-01 | -1.0103E+00 | 7.2166E-01 | -1.2183E-02 |
| 6 | -14.019 | -1.3341E-01 | -1.8536E-01 | 9.0849E-01 | -2.2199E+00 | 2.5347E+00 | -1.2481E+00 | -9.3792E-03 |
| 7 | -3.7334 | -1.6381E-01 | 1.2587E-01 | -9.1911E-02 | 4.6786E-02 | -1.1496E-02 | 8.0116E-04 | 9.2544E-06 |
| 8 | -18.738 | -1.2654E-01 | 5.0749E-02 | -4.1963E-03 | -1.2017E-03 | 2.7544E-04 | -1.6256E-05 | -3.0964E-08 |
| 9 | -12.564 | -6.8025E-02 | 2.0138E-02 | -3.9656E-03 | 3.0085E-04 | 1.3924E-05 | -2.3658E-06 | 1.8745E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0731 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 3.648 mm, 1.6 % above the printed 3.59 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
