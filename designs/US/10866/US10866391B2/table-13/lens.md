# Wide-angle lens, 4 elements, 2.1 mm, f/1.19

- lens: US10866391B2/table-13
- source: US10866391B2
- example: Table 13, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 1.19
- half_field_deg: 55.12
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.1 mm at f/1.19, with a half field of
55.12 degrees.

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
- Half field: 55.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.7698 | 0.9534 | 1.53 / 55.8 | element 1, asphere |
| 2 | -487.316 | 0.0744 | air | asphere |
| 3 | 1.38 | 0.8574 | 1.53 / 55.8 | element 2, asphere |
| 4 | 1.8407 | 0.7012 | air | asphere |
| 5 | infinity | 0.6111 | air | stop in the patent, stop |
| 6 | 6.2261 | 2.1416 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -1.9498 | 0.1425 | air | 6 in the patent, asphere |
| 8 | 2.6213 | 0.9402 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 3.4042 | 1.5337 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3451 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.8763 | 2.7718E-02 | -5.7673E-03 | 8.7383E-04 | -8.4358E-05 | 4.9687E-06 | -1.5908E-07 | 2.0995E-09 |
| 2 | 50 | 6.6613E-02 | -2.3884E-02 | 5.1463E-03 | -5.9107E-04 | 1.7962E-05 | 2.3107E-06 | -1.5741E-07 |
| 3 | -1.6804 | -5.7427E-02 | 5.5743E-02 | -4.5264E-02 | 1.901E-02 | -4.411E-03 | 5.5396E-04 | -3.033E-05 |
| 4 | -2.696 | 2.5305E-02 | 2.3294E-02 | 1.8381E-02 | -7.2852E-02 | 8.2071E-02 | -3.9615E-02 | 7.9054E-03 |
| 6 | -10.5679 | -1.504E-03 | -1.7641E-03 | 6.6516E-04 | -1.5659E-04 | -1.8532E-05 | 1.9529E-05 | -2.299E-06 |
| 7 | -0.5322 | -9.406E-03 | -3.903E-03 | 1.1226E-02 | -7.414E-03 | 2.3862E-03 | -3.8885E-04 | 2.5727E-05 |
| 8 | -5.8571 | 1.7037E-02 | -1.0356E-02 | 6.4613E-03 | -2.2809E-03 | 4.0137E-04 | -3.53E-05 | 1.248E-06 |
| 9 | -10.0865 | 2.2279E-02 | -1.8947E-02 | 1.133E-02 | -3.8602E-03 | 6.8129E-04 | -6.0241E-05 | 2.1222E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
