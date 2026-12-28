# Camera lens, 4 elements, 12 mm, f/2.6

- lens: US11262530B2/example-8
- source: US11262530B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 2.6
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens composed of five
optical elements". It has 4 elements and 10 aspheric surfaces. The focal length is 12 mm at f/2.6,
with a half field of 12.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.8946 | 1.305 | 1.544 / 55.86 | element 1, asphere |
| 3 | 28.4522 | 0.1973 | air | asphere |
| 4 | infinity | -0.1634 | air | stop |
| 5 | 15.3702 | 0.3321 | 1.661 / 20.37 | element 2, asphere |
| 6 | 4.9478 | 1.477 | air | asphere |
| 7 | 4.0881 | 0.7572 | 1.535 / 55.66 | element 3, asphere |
| 8 | 3.0544 | 1.012 | air | asphere |
| 9 | infinity | 0.3688 | 1.661 / 20.37 | asphere |
| 10 | infinity | 0.0641 | air | asphere |
| 11 | 6.0643 | 0.3 | 1.535 / 55.66 | element 4, asphere |
| 12 | 4.9352 | 0.788 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 3.9956 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.771667E-03 | 3.195294E-04 | -1.090329E-04 | -9.725341E-06 | 0 | 0 | 0 |
| 3 | 0 | -2.193891E-03 | 1.246537E-03 | -1.543791E-04 | -1.833102E-05 | 1.285392E-06 | 1.794405E-07 | 0 |
| 5 | 0 | -5.317759E-03 | 2.939068E-03 | 2.105347E-04 | -1.265847E-04 | 6.159471E-06 | 0 | 0 |
| 6 | -6.05 | -1.550873E-03 | 6.027491E-03 | -1.346818E-03 | 2.345925E-04 | 8.236647E-05 | -5.221581E-05 | 5.969376E-06 |
| 7 | 0 | -8.469342E-03 | -1.649764E-02 | 3.186224E-02 | -2.148406E-02 | 7.791396E-03 | -1.431143E-03 | 9.824146E-05 |
| 8 | 0 | -4.040501E-02 | 3.020201E-02 | -1.180549E-02 | 2.866936E-03 | 1.105435E-03 | -4.147172E-04 | 0 |
| 9 | 0 | -8.016024E-02 | 2.955546E-02 | 2.642715E-02 | -7.639896E-02 | 5.817589E-02 | -1.953787E-02 | 2.503901E-03 |
| 10 | 0 | -2.469279E-01 | 3.53842E-01 | -2.969362E-01 | 1.287777E-01 | -2.688228E-02 | 1.543597E-03 | 1.824327E-04 |
| 11 | 0 | -3.287085E-01 | 3.987325E-01 | -3.033254E-01 | 1.307088E-01 | -3.164461E-02 | 4.061342E-03 | -2.167431E-04 |
| 12 | -9 | -1.02171E-01 | 3.814934E-02 | 1.324256E-03 | -1.158606E-02 | 5.710189E-03 | -1.170815E-03 | 8.868237E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.5 deg | 2.62 | mm | 0.0524 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 2.67816): ih 2.62 is the same nominal sensor value in every
  example; the printed data at ω 12.5 give 2.68 (distortion).
