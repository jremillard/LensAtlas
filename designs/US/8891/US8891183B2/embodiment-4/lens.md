# Miniature camera lens, 6 elements, 3.36 mm, f/2.4

- lens: US8891183B2/embodiment-4
- source: US8891183B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- f_number: 2.4
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
6 elements and 12 aspheric surfaces. The focal length is 3.36 mm at f/2.4, with a half field of 40
degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.307 | 0.298 | 1.544 / 55.9 | element 1, asphere |
| 2 | -23.788 | 0.061 | air | asphere |
| 3 | infinity | -0.021 | air | stop |
| 4 | 2.456 | 0.4 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.733 | 0.245 | air | asphere |
| 6 | 32.143 | 0.462 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.938 | 0.248 | air | asphere |
| 8 | -0.793 | 0.26 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.097 | 0.03 | air | asphere |
| 10 | 1.405 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | 4.874 | 0.243 | air | asphere |
| 12 | 2.008 | 1.11 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.73 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.426 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 26.063 | 1.4507E-02 | 8.4809E-02 | -4.7091E-02 | 4.1835E-02 | -1.2355E-02 | 0 | 0 |
| 2 | -1 | -1.0862E-02 | 6.2309E-01 | -1.4819E+00 | 2.1526E+00 | -1.383E+00 | 0 | 0 |
| 4 | -1.6311 | -1.7432E-01 | 5.7744E-01 | -1.869E+00 | 2.6862E+00 | -2.1822E+00 | 0 | 0 |
| 5 | -43.697 | -2.5314E-01 | -7.9586E-02 | -1.3546E-01 | -7.0004E-02 | 3.5345E-01 | -3.4009E-01 | 8.6055E-04 |
| 6 | 0.99292 | -1.6833E-01 | -8.0668E-02 | -1.6176E-01 | 2.0282E-01 | 3.5138E-01 | -2.6687E-01 | 9.7129E-06 |
| 7 | -1.1636 | -1.5193E-01 | -1.3498E-01 | -4.964E-02 | 2.3882E-01 | -6.524E-02 | -6.1906E-03 | -1.1161E-05 |
| 8 | -3.3213 | -4.1936E-01 | 8.7396E-02 | 5.9282E-01 | -6.5224E-01 | 4.2538E-01 | -1.3594E-01 | 0 |
| 9 | 1.4998 | -3.4465E-01 | 3.7891E-01 | 1.8037E-02 | -1.234E-01 | 7.6192E-02 | -6.5596E-03 | 0 |
| 10 | -10.931 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -15.756 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.4507 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
