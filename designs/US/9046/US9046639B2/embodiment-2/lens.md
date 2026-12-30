# Miniature camera lens, 5 elements, 1.883 mm, f/2.1

- lens: US9046639B2/embodiment-2
- source: US9046639B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.883
- f_number: 2.1
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Slim lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 1.883 mm at f/2.1, with a half field
of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.69709 | 0.23 | 1.525 / 56 | element 1, asphere |
| 2 | 1.30663 | 0.541 | air | asphere |
| 3 | 1.08086 | 0.391 | 1.544 / 56.1 | element 2, asphere |
| 4 | 17.89381 | 0.004 | air | asphere |
| 5 | infinity | 0.337 | air | stop |
| 6 | -3.89586 | 0.23 | 1.632 / 23.4 | element 3, asphere |
| 7 | 1.77497 | 0.02 | air | asphere |
| 8 | 3.23151 | 1.025 | 1.515 / 57 | element 4, asphere |
| 9 | -0.53716 | 0.02 | air | asphere |
| 10 | 1.23669 | 0.346 | 1.532 / 56 | element 5, asphere |
| 11 | 0.46371 | 0.477 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.1 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.39746 | 1.35386E-01 | -1.4062E-02 | 1.04841E-01 | -9.84092E-02 | -3.48617E-02 | 1.96253E-01 | -1.19462E-01 |
| 2 | 0 | 1.48926E-01 | 1.49991E-01 | 2.72808E-01 | -2.18826E-01 | 5.32512E-01 | 6.54827E-01 | 1.35023E+00 |
| 3 | 0 | 1.80802E-03 | 2.02861E-01 | 1.14747E-01 | -7.42348E-01 | 3.41062E+00 | -1.28476E+00 | -4.81488E+00 |
| 4 | 0 | -1.63235E-01 | -1.23685E-01 | 5.8395E-01 | -1.83919E-01 | -5.65425E-01 | -4.44073E+00 | -6.4584E-01 |
| 6 | 0 | -1.23743E+00 | 1.4578E+00 | -5.6777E+00 | 4.13475E+00 | 3.61692E-01 | 3.13013E+00 | -1.58289E+00 |
| 7 | -32.5316 | -3.41237E-01 | 2.66984E-01 | -1.39377E-01 | -9.40311E-02 | 3.28711E-01 | 4.94995E-01 | -7.04954E-01 |
| 8 | 0 | -1.20728E-01 | 6.77689E-02 | 2.17182E-01 | -1.0194E-01 | -1.04839E-01 | 1.01297E-01 | -2.26902E-02 |
| 9 | -3.21056 | -4.26344E-01 | 3.65135E-01 | -1.67677E-01 | 1.38782E-02 | 1.45857E-01 | 7.69914E-02 | -6.65587E-02 |
| 10 | -5.39935 | -1.74615E-01 | 9.43986E-02 | -9.28072E-03 | -2.37686E-02 | 2.39528E-03 | 5.26031E-03 | -1.10088E-03 |
| 11 | -3.85869 | -1.68571E-01 | 9.24963E-02 | -4.79325E-02 | 9.61363E-03 | 1.66219E-04 | -7.96961E-04 | 2.42628E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88262 | mm | 0.00753 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -5.100522 | mm | 0.0408 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.090202 | mm | 0.0167 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 0.983162 | mm | 0.00787 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power |  | 1.287 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
