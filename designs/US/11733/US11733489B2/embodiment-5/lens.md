# Miniature camera lens, 5 elements, 4.35 mm, f/2.1

- lens: US11733489B2/embodiment-5
- source: US11733489B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 2.1
- half_field_deg: 38.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece infrared single
wavelength lens system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.35 mm at
f/2.1, with a half field of 38.56 degrees.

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
- Half field: 38.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.596 | 0.866 | 1.54 / 56 | element 1, asphere |
| 2 | 1.832 | 1.29 | air | asphere |
| 3 | infinity | 0.058 | air | stop |
| 4 | 10.361 | 2.063 | 1.54 / 56 | element 2, asphere |
| 5 | -1.917 | 0.036 | air | asphere |
| 6 | 6.641 | 1.215 | 1.64 / 22.5 | element 3, asphere |
| 7 | 1.918 | 0.525 | air | asphere |
| 8 | 5.543 | 2.026 | 1.69 / 53.2 | element 4, asphere |
| 9 | -4.446 | 0.035 | air | asphere |
| 10 | -11.235 | 0.67 | 1.64 / 22.5 | element 5, asphere |
| 11 | 25.732 | 0.974 | air | asphere |
| 12 | infinity | 0.3 | 1.52 / 64.2 |  |
| 13 | infinity | 2.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7524 | 1.7757E-02 | -4.4838E-03 | 3.2464E-04 | 4.939E-05 | -2.8722E-05 | 5.5068E-06 | -4.0944E-07 |
| 2 | -0.043877 | 4.5892E-02 | 5.2528E-03 | -3.6077E-03 | -4.3753E-04 | 1.5141E-03 | -4.1663E-04 | 2.1334E-06 |
| 4 | 20.351 | 7.962E-03 | -1.0829E-02 | 1.2315E-02 | -9.1609E-03 | 3.4208E-03 | -6.2165E-04 | 4.276E-05 |
| 5 | -0.6682 | 3.7782E-02 | -2.0206E-02 | 7.5468E-03 | -2.1205E-03 | 3.1353E-04 | -1.2523E-05 | -1.2861E-06 |
| 6 | 4.4486 | -7.6801E-03 | -1.4553E-03 | 2.086E-03 | -1.4266E-03 | 4.2637E-04 | -6.4046E-05 | 4.1444E-06 |
| 7 | -4.5942 | -1.4066E-02 | 1.3935E-02 | -4.3365E-03 | 4.1008E-04 | 1.444E-04 | -4.9883E-05 | 4.8962E-06 |
| 8 | -8.3499 | -9.5683E-04 | 2.1021E-03 | -1.2226E-04 | -5.0384E-05 | 0 | 0 | 0 |
| 9 | 0.78071 | -2.6076E-03 | -8.7479E-04 | 4.089E-04 | -4.1108E-05 | 0 | 0 | 0 |
| 10 | -65.537 | -2.53E-02 | 1.5776E-04 | 9.3293E-05 | 1.3285E-04 | -7.4365E-06 | -2.4785E-06 | 2.5995E-07 |
| 11 | 116.68 | -4.375E-03 | -8.7066E-04 | 5.888E-04 | -7.7744E-05 | 2.8849E-06 | 7.9615E-07 | -1.2012E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
