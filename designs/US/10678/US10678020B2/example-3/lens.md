# Miniature camera lens, 6 elements, 4.95 mm, f/2.3

- lens: US10678020B2/example-3
- source: US10678020B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.95
- f_number: 2.3
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.95 mm at f/2.3, with a half field of 18 degrees.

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
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7482 | 0.8942 | 1.544 / 55.86 | element 1, asphere |
| 2 | -4.5726 | 0.04 | air | asphere |
| 3 | 132.2669 | 0.207 | 1.661 / 20.37 | element 2, stop, asphere |
| 4 | 3.6 | 0.2 | air | asphere |
| 5 | 18.1383 | 0.3642 | 1.535 / 55.66 | element 3, asphere |
| 6 | 18.0502 | 0.7476 | air | asphere |
| 7 | -2.998 | 0.213 | 1.544 / 55.86 | element 4, asphere |
| 8 | -39.1973 | 0.3124 | air | asphere |
| 9 | 13.8817 | 0.3539 | 1.661 / 20.37 | element 5, asphere |
| 10 | -10.5054 | 0.07 | air | asphere |
| 11 | -5.132 | 0.5021 | 1.535 / 55.66 | element 6, asphere |
| 12 | 10.483 | 0.0101 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.17 |  |
| 14 | infinity | 0.8137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.65817 | 2.62123E-02 | -1.860909E-03 | -9.541409E-03 | 1.429125E-02 | -1.151462E-02 | 5.12161E-03 | -9.209958E-04 |
| 2 | -10.46659 | 1.270284E-02 | 1.488725E-01 | -3.05583E-01 | 3.304381E-01 | -2.057247E-01 | 6.893918E-02 | -9.304175E-03 |
| 3 | 0 | 1.195607E-02 | 2.272704E-01 | -2.410696E-01 | -1.082214E-01 | 4.451042E-01 | -3.833937E-01 | 1.199775E-01 |
| 4 | -2.358967 | 6.743211E-02 | 1.453684E-01 | 1.829561E-01 | -9.230553E-01 | 1.340656E+00 | -1.069235E+00 | 4.166469E-01 |
| 5 | 0 | 1.214149E-01 | 7.793503E-02 | -5.909296E-04 | -1.504283E-01 | 7.64741E-02 | 0 | 0 |
| 6 | 0 | -8.820284E-04 | 2.400965E-02 | -9.379072E-02 | 3.142787E-02 | -3.799053E-02 | 0 | 0 |
| 7 | 9.673547 | -2.502225E-01 | 4.990274E-01 | -1.924435E-01 | -3.549282E-01 | 1.436517E-01 | 0 | 0 |
| 8 | 98.99756 | -3.163239E-01 | 5.705373E-01 | -3.488634E-02 | -4.123792E-01 | 2.004521E-01 | 0 | 0 |
| 9 | 0 | -1.530626E-01 | -2.999588E-01 | 7.921745E-01 | -9.765142E-01 | 6.146528E-01 | -1.506038E-01 | 0 |
| 10 | 71.37419 | -5.853174E-02 | -2.994899E-01 | 5.170956E-01 | -4.199935E-01 | 1.756842E-01 | -2.698906E-02 | 0 |
| 11 | 8.042867 | -1.911985E-01 | 1.308913E-01 | 4.024057E-02 | -5.110691E-02 | 1.033988E-02 | 0 | 0 |
| 12 | 45.66465 | -2.01796E-01 | 1.666859E-01 | -1.025963E-01 | 3.504971E-02 | -5.775045E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.95 | mm | 0.0198 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.96 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 18.0 deg | 1.66 | mm | 0.0332 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- **Doubtful value** `bf` (calculated 0.967956): printed bf is the table distance from r12 to the
  image plane with the filter in air (0.962), not the paraxial focus (0.968).
