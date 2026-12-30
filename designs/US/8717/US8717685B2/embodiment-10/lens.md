# Miniature camera lens, 6 elements, 3.59 mm, f/2.2

- lens: US8717685B2/embodiment-10
- source: US8717685B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.2
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.59 mm at f/2.2, with a half field of
37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.154 | air | stop |
| 2 | 2.162 | 0.39 | 1.566 / 61.1 | element 1, asphere |
| 3 | -95.465 | 0.1 | air | asphere |
| 4 | 2.374 | 0.24 | 1.607 / 26.6 | element 2, asphere |
| 5 | 1.404 | 0.358 | air | asphere |
| 6 | 9.205 | 0.679 | 1.592 / 60.6 | element 3, asphere |
| 7 | -4.399 | 0.208 | air | asphere |
| 8 | -1.036 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.812 | 0.05 | air | asphere |
| 10 | 1.266 | 0.3 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.759 | 0.65 | air | asphere |
| 12 | 2.422 | 0.375 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.25 | 0.492 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.16819 | 1.0743E-02 | 6.3634E-03 | 2.6209E-02 | -3.9615E-02 | 2.2328E-02 | 0 | 0 |
| 3 | -1 | -4.828E-02 | 2.6828E-01 | -4.5132E-01 | 3.5558E-01 | -1.0783E-01 | 0 | 0 |
| 4 | -30 | -2.1656E-02 | 5.2325E-02 | -7.4965E-02 | -5.7995E-02 | 5.6431E-02 | 0 | 0 |
| 5 | -8.1963 | 4.612E-02 | -3.8797E-02 | 1.8738E-02 | -4.0106E-02 | 6.4676E-03 | 1.8672E-02 | 0 |
| 6 | -17.237 | -7.0088E-02 | 1.5342E-02 | -2.1693E-02 | -4.4391E-02 | 5.21E-02 | -4.2578E-03 | 0 |
| 7 | -17.725 | -1.0452E-01 | -8.6549E-02 | 4.1746E-02 | 8.0877E-02 | -8.0933E-02 | 2.0594E-02 | 0 |
| 8 | -5.833 | -5.7837E-02 | -2.8197E-01 | 7.5018E-01 | -6.4928E-01 | 2.672E-01 | -4.6054E-02 | 0 |
| 9 | -0.6481 | -6.6907E-02 | 2.0149E-02 | 2.3062E-01 | -2.3437E-01 | 9.9447E-02 | -1.5996E-02 | 0 |
| 10 | -8.8408 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 1.6082 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -22.142 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -4.6401 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
