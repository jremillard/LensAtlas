# Miniature camera lens, 6 elements, 3.62 mm, f/2.5

- lens: US8891183B2/embodiment-7
- source: US8891183B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.5
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
6 elements and 12 aspheric surfaces. The focal length is 3.62 mm at f/2.5, with a half field of 38.1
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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.68 | 0.327 | 1.544 / 55.9 | element 1, asphere |
| 2 | 7.141 | -0.011 | air | asphere |
| 3 | infinity | 0.059 | air | stop |
| 4 | 2.675 | 0.324 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.77 | 0.241 | air | asphere |
| 6 | 9.632 | 0.317 | 1.535 / 56.3 | element 3, asphere |
| 7 | -7.164 | 0.321 | air | asphere |
| 8 | -0.802 | 0.25 | 1.65 / 21.4 | element 4, asphere |
| 9 | -2.308 | 0.03 | air | asphere |
| 10 | 1.518 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.915 | 0.175 | air | asphere |
| 12 | 1.339 | 0.97 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.776 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.767 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.7367 | -5.8877E-02 | -1.5218E-02 | -1.1046E-01 | 7.1568E-02 | -5.2634E-03 | 0 | 0 |
| 2 | -20 | -4.2876E-01 | 8.0126E-01 | -1.3444E+00 | 1.3712E+00 | -6.1886E-01 | 0 | 0 |
| 4 | -9.1905 | -4.0791E-01 | 7.6732E-01 | -1.1857E+00 | 1.1483E+00 | -6.5028E-01 | 0 | 0 |
| 5 | -11.423 | -2.5103E-01 | -7.1893E-02 | 9.3354E-02 | -3.3776E-01 | 3.8789E-01 | -1.5975E-01 | 0 |
| 6 | -16.42 | -1.7332E-01 | -2.0599E-01 | -6.0796E-02 | 3.2643E-01 | -2.5277E-01 | 2.1556E-01 | 0 |
| 7 | -15.689 | -9.9585E-02 | -2.179E-01 | 8.4959E-02 | 1.3792E-01 | -1.9628E-01 | 1.6262E-01 | 0 |
| 8 | -3.4212 | -3.9556E-01 | 6.2201E-02 | 5.284E-01 | -6.1962E-01 | 5.3112E-01 | -2.0167E-01 | 0 |
| 9 | 1.3379 | -3.8826E-01 | 3.4201E-01 | -3.5371E-02 | -5.1732E-02 | 9.492E-02 | -3.7162E-02 | 0 |
| 10 | -9.2542 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -7.8185 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -3.2266 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
