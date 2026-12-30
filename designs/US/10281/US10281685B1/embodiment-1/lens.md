# Miniature camera lens, 6 elements, 4.561 mm, f/2.2

- lens: US10281685B1/embodiment-1
- source: US10281685B1
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.561
- f_number: 2.2
- half_field_deg: 40.695
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.561 mm at f/2.2, with a half field of
40.695 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.25 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.695 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.749 | 0.592 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 16.775 | 0.062 | air | asphere |
| 3 | 8.748 | 0.293 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.16 | 0.508 | air | asphere |
| 5 | -86.862 | 0.25 | 1.713 / 53.87 | element 3, asphere |
| 6 | -8.901 | 0.332 | air | asphere |
| 7 | -4.792 | 0.407 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -11.211 | 0.365 | air | asphere |
| 9 | 3.077 | 0.702 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -11.012 | 0.637 | air | asphere |
| 11 | -1.315 | 0.25 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -9.298 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.28714 | 4.5991E-03 | 3.9051E-03 | -2.3236E-02 | 1.7067E-03 | 1.9935E-03 | 1.6097E-02 | -1.8707E-02 |
| 2 | 145.22 | -1.1511E-01 | 1.1704E-01 | -3.8109E-02 | -4.8003E-02 | 3.4577E-03 | 1.2618E-02 | -3.6018E-03 |
| 3 | 46.787 | -1.4709E-01 | 1.9621E-01 | -6.2838E-02 | -4.3936E-02 | -4.3364E-03 | 1.5972E-02 | 3.9755E-03 |
| 4 | 4.1998 | -6.3472E-02 | 9.5875E-02 | -3.0619E-02 | 3.6001E-03 | -3.9498E-02 | 4.4032E-02 | -1.2439E-02 |
| 5 | 0 | -1.1126E-01 | -2.2827E-02 | -1.3706E-02 | -1.8489E-02 | 4.8639E-02 | 5.5256E-06 | -4.9677E-03 |
| 6 | -21.402 | -9.087E-02 | -3.9278E-02 | 1.0535E-02 | 1.8038E-02 | -1.0435E-02 | 6.1081E-03 | 2.1784E-03 |
| 7 | -67.725 | -1.0824E-01 | 7.6355E-02 | -1.268E-02 | -1.4308E-03 | 1.4356E-03 | -1.5183E-03 | 3.588E-04 |
| 8 | -60.549 | -1.1357E-01 | 6.0884E-02 | -2.0836E-03 | -2.3399E-03 | -3.3045E-04 | 1.2499E-04 | 4.9739E-06 |
| 9 | -4.8855 | -6.8939E-02 | 3.8455E-03 | 1.7391E-04 | -9.4978E-04 | 6.0137E-04 | -1.878E-04 | 2.2561E-05 |
| 10 | 0 | 2.5901E-02 | -3.0101E-02 | 9.07E-03 | -1.5516E-03 | 1.7367E-04 | -1.5383E-05 | 6.5976E-07 |
| 11 | -1.8601 | 2.2064E-02 | -1.5736E-02 | 5.8107E-03 | -9.9106E-04 | 8.9585E-05 | -4.233E-06 | 8.4472E-08 |
| 12 | -13.133 | 6.4569E-03 | -8.1168E-03 | 2.6529E-03 | -5.135E-04 | 5.2484E-05 | -2.6751E-06 | 5.9188E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.561 | mm | 0.0182 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
