# Miniature camera lens, 5 elements, 4.198 mm

- lens: US9256053B2/example-2
- source: US9256053B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.198
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.198
mm.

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
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.21985 | 0.65 | 1.5434 / 56.04 | element 1, asphere |
| 2 | -19.3296 | 0.019 | air | asphere |
| 3 | -50.14063 | 0.203 | 1.63551 / 23.9 | element 2, asphere |
| 4 | 2.85352 | 0.059 | air | asphere |
| 5 | infinity | 0.347 | air | stop |
| 6 | -2.75218 | 0.526 | 1.63551 / 23.9 | element 3, asphere |
| 7 | -3.15253 | 0.552 | air | asphere |
| 8 | -1.56264 | 0.338 | 1.5434 / 56.04 | element 4, asphere |
| 9 | -1.20206 | 0.625 | air | asphere |
| 10 | -12.72238 | 0.2 | 1.5434 / 56.04 | element 5, asphere |
| 11 | 2.01524 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.8420898 | 3.2951474E-01 | -2.0525052E-01 | 1.6948452E-01 | -1.1209684E-02 | -2.3256893E-03 | -1.4351598E-02 |
| 2 | -11.000009 | 1.1796924E-01 | -1.1119895E-01 | 2.0745686E-01 | -2.4795691E-01 | 6.1670633E-02 | 7.3514425E-02 |
| 3 | 9 | 1.0214963E-01 | -2.7410216E-02 | 2.3910481E-01 | -7.7901878E-01 | 1.0999936E+00 | -4.6463219E-01 |
| 4 | 7.2590464 | 3.0281595E-02 | 8.2658998E-02 | -1.4429864E-02 | 1.1122259E-01 | 4.184363E-01 | 2.7086248E-02 |
| 6 | -10.9999902 | -8.5873701E-02 | -3.0785316E-01 | 8.7609895E-01 | -1.0180307E+00 | 4.4889302E-01 | 0 |
| 7 | 6.7719996 | 4.4334651E-02 | -6.2910042E-02 | 1.3616741E-01 | -4.0879099E-02 | 1.2327916E-02 | 0 |
| 8 | -3.2808747 | 3.8163556E-02 | -2.9664484E-02 | -1.701204E-01 | 2.011016E-01 | -1.026624E-01 | 1.6674197E-02 |
| 9 | -3.8448612 | 2.2246212E-02 | 1.1300139E-02 | -6.7691164E-02 | 4.1372374E-02 | -1.0792564E-02 | 2.8071879E-04 |
| 10 | -11.000007 | -2.5082778E-02 | -1.8460873E-02 | 2.3141628E-02 | -9.4514868E-03 | 1.6289584E-03 | -1.0067405E-04 |
| 11 | -11.000006 | -8.3461626E-02 | 4.0890004E-02 | -1.6194409E-02 | 4.2212011E-03 | -6.5801516E-04 | 4.1586946E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.198 | mm | 0.0168 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
