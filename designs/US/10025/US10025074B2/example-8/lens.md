# Miniature camera lens, 6 elements, 4.178 mm, f/2.02

- lens: US10025074B2/example-8
- source: US10025074B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.178
- f_number: 2.02
- half_field_deg: 42.08
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging lens and imaging unit". It has
6 elements and 12 aspheric surfaces. The focal length is 4.178 mm at f/2.02, with a half field of
42.08 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.26 | air |  |
| 2 | infinity | -0.26 | air | stop |
| 3 | 1.7222 | 0.703 | 1.534 / 55.64 | element 1, asphere |
| 4 | 21.4769 | 0.03 | air | asphere |
| 5 | 22.6809 | 0.2 | 1.65 / 21.5 | element 2, asphere |
| 6 | 3.568 | 0.282 | air | asphere |
| 7 | 7.7248 | 0.335 | 1.534 / 55.64 | element 3, asphere |
| 8 | 126.0159 | 0.288 | air | asphere |
| 9 | -85.473 | 0.4 | 1.534 / 55.64 | element 4, asphere |
| 10 | -25 | 0.343 | air | asphere |
| 11 | 18.5789 | 0.782 | 1.534 / 55.64 | element 5, asphere |
| 12 | -8.1297 | 0.375 | air | asphere |
| 13 | 2.338 | 0.49 | 1.534 / 55.64 | element 6, asphere |
| 14 | 1.0987 | 0.525 | air | asphere |
| 15 | infinity | 0.115 | 1.517 / 64.2 |  |
| 16 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.5615 | 0 | 7.82788E-03 | 0 | 4.15851E-02 | 0 | -1.23716E-01 | 0 |
| 4 | 0 | 0 | 3.28777E-03 | 0 | -4.14812E-02 | 0 | 1.32527E-01 | 0 |
| 5 | 0 | 0 | 2.47199E-02 | 0 | -9.07247E-03 | 0 | -1.49026E-02 | 0 |
| 6 | -25.3593 | 0 | 9.17159E-02 | 0 | 3.36735E-02 | 0 | -3.8109E-01 | 0 |
| 7 | -10 | 0 | -4.52181E-02 | 0 | 3.83694E-02 | 0 | -5.23294E-01 | 0 |
| 8 | 9.6285 | 0 | 2.83851E-03 | 0 | -1.70968E-01 | 0 | 2.25624E-01 | 0 |
| 9 | -13.7287 | 0 | 4.88521E-02 | 0 | -1.23984E-01 | 0 | 8.63768E-02 | 0 |
| 10 | -8.8506 | 0 | 7.12417E-02 | 0 | -1.50701E-01 | 0 | 1.65094E-01 | 0 |
| 11 | -34.2345 | -9.81049E-03 | 5.71051E-02 | -2.61209E-02 | 3.21568E-02 | -1.73771E-01 | 1.88033E-01 | -6.26787E-02 |
| 12 | 0 | -3.10512E-03 | -2.22757E-01 | 4.77912E-01 | -4.0316E-01 | 8.11983E-02 | 5.81263E-02 | 1.67386E-02 |
| 13 | -50 | 1.10283E-01 | -4.91892E-01 | 2.19852E-01 | 8.56624E-04 | 6.0542E-03 | -9.86168E-03 | -2.71188E-04 |
| 14 | -9.1615 | 1.89084E-01 | -3.64554E-01 | 1.13178E-01 | 1.01156E-01 | -7.8507E-02 | 1.14718E-02 | 2.45667E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.78572E-01 | 0 | -1.27436E-01 | 0 | 3.23197E-02 | 0 | 0 |
| 4 | -2.81633E-01 | 0 | 2.28846E-01 | 0 | -6.4163E-02 | 0 | 0 |
| 5 | 1.71077E-01 | 0 | -4.31909E-01 | 0 | 4.28592E-01 | 0 | -1.44835E-01 |
| 6 | 1.06788E+00 | 0 | -1.44316E+00 | 0 | 9.64755E-01 | 0 | -2.39422E-01 |
| 7 | 1.25031E+00 | 0 | -1.51333E+00 | 0 | 8.29728E-01 | 0 | -1.26167E-01 |
| 8 | -4.16775E-01 | 0 | 5.08244E-01 | 0 | -3.42812E-01 | 0 | 1.03982E-01 |
| 9 | -8.22991E-02 | 0 | 3.64883E-02 | 0 | 5.68986E-03 | 0 | -5.00536E-03 |
| 10 | -1.51478E-01 | 0 | 8.41593E-02 | 0 | -2.3332E-02 | 0 | 2.47796E-03 |
| 11 | -6.81704E-03 | 2.20235E-03 | 3.31918E-03 | -3.12203E-03 | 8.83868E-04 | 4.09384E-04 | -1.41035E-04 |
| 12 | -4.41491E-02 | 7.91484E-03 | 3.08625E-03 | 4.45862E-04 | -4.48077E-05 | -3.80833E-04 | 9.088E-05 |
| 13 | 1.2505E-03 | -1.47993E-05 | -1.33238E-04 | 4.77924E-06 | 9.32242E-06 | 5.72835E-07 | -5.29106E-07 |
| 14 | 1.30494E-04 | -8.39541E-05 | -1.11912E-04 | -3.40277E-06 | 1.30929E-05 | -6.69492E-07 | -2.60477E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.178 | mm | 0.0167 | printed | lens table of Example 8 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.531 | mm | 0.0522 | printed | lens table of Example 8 in text.md |
| f_element6 | focal length of element 6 in air |  | -4.499 | mm | 0.036 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks surface 2 as
  the stop (STO).
