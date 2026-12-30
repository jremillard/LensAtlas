# Miniature camera lens, 7 elements

- lens: US11567295B2/example-6
- source: US11567295B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 10 aspheric surfaces. The patent prints no focal length; the table gives 2.349 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.21075 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.95 | 1.64 / 60.2 | element 1 |
| 2 | 3.3979 | 1.3079 | air |  |
| 3 | -14.7955 | 1.2163 | 1.55 / 56.11 | element 2, asphere |
| 4 | 14.7133 | 0.5044 | air | asphere |
| 5 | 5.1469 | 2.9535 | 1.81 / 46.59 | element 3 |
| 6 | -6.1642 | 0.4215 | air | conic |
| 7 | 5.983 | 0.8455 | 1.55 / 56.11 | element 4, asphere |
| 8 | -2.2498 | 0.035 | air | asphere |
| 9 | -65.7978 | 0.37 | 1.67 / 20.37 | element 5, asphere |
| 10 | 2.8209 | 0.5445 | air | asphere |
| 11 | -68.7555 | 0.83 | 1.55 / 56.11 | element 6, asphere |
| 12 | -2.1737 | 0.1359 | air | asphere |
| 13 | 3.0029 | 0.3779 | 1.55 / 56.11 | element 7, asphere |
| 14 | 1.1932 | 0.2316 | air | asphere |
| 15 | infinity | 0.21 | 1.53 / 55.77 |  |
| 16 | infinity | 1.0673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -31.4584 | 2.3646E-02 | -4.3779E-03 | 1.0025E-03 | -1.6326E-04 | 1.8522E-05 | -1.246E-06 | 3.5064E-08 |
| 4 | 37.4917 | 3.3998E-02 | -4.8003E-03 | 2.7339E-03 | -1.0697E-03 | 3.3975E-04 | -5.7373E-05 | 3.4741E-06 |
| 6 | 0.03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | -4.3107 | -2.0887E-02 | -1.2809E-01 | 5.8057E-01 | -1.8105E+00 | 3.0302E+00 | -2.6713E+00 | 9.4607E-01 |
| 8 | -1.9398 | -7.9458E-02 | 8.3445E-02 | -2.1549E-01 | 2.6219E-01 | -2.1697E-01 | 1.0507E-01 | -2.483E-02 |
| 9 | 99.99 | -6.7415E-02 | 1.3182E-01 | -2.5531E-01 | 2.9391E-01 | -2.0579E-01 | 8.1274E-02 | -1.3587E-02 |
| 10 | -7.0581 | 1.2438E-02 | 2.9412E-02 | -4.4057E-02 | 3.3828E-02 | -1.4741E-02 | 3.323E-03 | -2.8092E-04 |
| 11 | -57.3824 | 1.809E-02 | -4.8689E-02 | 5.352E-02 | -3.154E-02 | 1.0681E-02 | -1.9226E-03 | 1.1981E-04 |
| 12 | -5.6645 | -6.1669E-02 | 1.5629E-02 | -2.2107E-02 | 3.0731E-02 | -1.364E-02 | 2.5241E-03 | -1.7116E-04 |
| 13 | -38.1675 | -2.0421E-01 | -1.5988E-02 | 6.7432E-02 | -2.7104E-02 | 4.9756E-03 | -4.5125E-04 | 1.6412E-05 |
| 14 | -4.2324 | -1.6656E-01 | 8.1705E-02 | -2.8464E-02 | 6.6871E-03 | -9.8937E-04 | 8.1868E-05 | -2.8667E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.0673 | mm | 0.047 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.349 mm follows from the table.
