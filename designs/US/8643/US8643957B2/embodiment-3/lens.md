# Miniature camera lens, 6 elements, 3.07 mm, f/2.25

- lens: US8643957B2/embodiment-3
- source: US8643957B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.07
- f_number: 2.25
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
6 elements and 12 aspheric surfaces. The focal length is 3.07 mm at f/2.25, with a half field of 42
degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.097 | air | stop |
| 2 | 2.044 | 0.391 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.896 | 0.144 | air | asphere |
| 4 | -40.716 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 9.801 | 0.115 | air | asphere |
| 6 | 3.745 | 0.466 | 1.544 / 55.9 | element 3, asphere |
| 7 | -8.681 | 0.358 | air | asphere |
| 8 | -0.764 | 0.24 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.272 | 0.05 | air | asphere |
| 10 | 4.231 | 0.82 | 1.535 / 56.3 | element 5, asphere |
| 11 | -0.957 | 0.141 | air | asphere |
| 12 | 2.85 | 0.359 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.678 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.353 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.3248 | 5.2927E-03 | 2.1309E-01 | -9.8985E-01 | 1.0093E+00 | 2.0282E+00 | -3.6199E+00 |
| 3 | -0.71896 | -6.3827E-02 | 4.3596E-02 | 3.0858E-01 | -1.2847E+00 | 6.6948E-01 | -3.4242E-01 |
| 4 | -1 | -1.5463E-01 | 5.5086E-01 | -1.1478E+00 | 1.0977E+00 | 1.4439E-02 | -1.9141E+00 |
| 5 | -1 | -2.5645E-01 | 3.8028E-01 | -2.4809E-01 | 2.853E-02 | -2.7697E-01 | 1.1117E-01 |
| 6 | -29.829 | -1.7796E-01 | 8.9247E-04 | 8.4462E-02 | -1.4847E-01 | -1.1046E-01 | 1.2588E-01 |
| 7 | -0.089756 | -2.5449E-02 | -1.7415E-01 | 4.258E-02 | -2.8959E-03 | -1.0789E-03 | 2.1627E-03 |
| 8 | -1.7363 | 3.5816E-01 | -8.8064E-01 | 1.1289E+00 | -9.2844E-01 | 5.9843E-01 | -1.9897E-01 |
| 9 | -2.9026 | 1.322E-01 | -2.758E-01 | 3.2915E-01 | -2.4342E-01 | 1.3126E-01 | -3.231E-02 |
| 10 | -0.808 | -1.6181E-01 | 1.703E-01 | -9.2404E-02 | 1.4996E-02 | 8.2524E-04 | -4.4294E-04 |
| 11 | -5.7893 | -6.7853E-02 | -8.8065E-04 | 1.0513E-01 | -8.6056E-02 | 2.5943E-02 | -2.7224E-03 |
| 12 | -30 | -1.2481E-01 | 3.372E-02 | -6.1272E-03 | 5.6024E-04 | 1.8549E-04 | -3.5109E-05 |
| 13 | -4.3731 | -7.724E-02 | 2.3724E-02 | -6.1096E-03 | 1.1147E-03 | -1.3024E-04 | 6.9135E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07 | mm | 0.0123 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
