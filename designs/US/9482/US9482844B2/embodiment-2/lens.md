# Miniature camera lens, 5 elements, 3.83 mm, f/1.86

- lens: US9482844B2/embodiment-2
- source: US9482844B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 1.86
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.83 mm at f/1.86, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.419 | air | stop |
| 2 | 1.449 | 0.634 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.204 | 0.05 | air | asphere |
| 4 | 6.255 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.169 | 0.471 | air | asphere |
| 6 | 21.444 | 0.25 | 1.639 / 23.5 | element 3, asphere |
| 7 | 18.079 | 0.475 | air | asphere |
| 8 | -9.722 | 0.612 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.227 | 0.49 | air | asphere |
| 10 | -2.989 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.065 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.5257 | 2.3413E-01 | -2.1382E-01 | 3.7134E-01 | -5.1392E-01 | 4.2616E-01 | -1.5337E-01 |
| 3 | -89.998 | -2.7687E-01 | 8.5244E-01 | -1.4724E+00 | 1.5409E+00 | -9.1087E-01 | 2.1974E-01 |
| 4 | 17.81 | -4.2422E-01 | 1.2402E+00 | -2.1096E+00 | 2.2877E+00 | -1.4317E+00 | 3.9795E-01 |
| 5 | 3.1367 | -2.3118E-01 | 6.3288E-01 | -1.1647E+00 | 1.6026E+00 | -1.4016E+00 | 6.1333E-01 |
| 6 | -5.33 | -2.702E-01 | -4.556E-02 | 8.9944E-02 | -2.8315E-01 | 1.9881E-01 | 0 |
| 7 | -89.997 | -2.1332E-01 | -3.1299E-02 | 6.1223E-02 | -1.0256E-01 | 5.1882E-02 | 1.3617E-02 |
| 8 | -74.584 | -2.9226E-02 | 6.5553E-02 | -7.8886E-02 | 4.825E-02 | -1.4196E-02 | 1.5731E-03 |
| 9 | -3.3655 | -3.2794E-02 | 5.5136E-02 | -1.2247E-02 | -1.1795E-03 | 6.0072E-04 | -5.4513E-05 |
| 10 | -0.78988 | 9.0244E-03 | -1.7787E-02 | 1.2624E-02 | -3.1E-03 | 3.4201E-04 | -1.4412E-05 |
| 11 | -12.933 | -4.5957E-02 | 1.0882E-02 | -2.3163E-03 | 1.9912E-04 | 6.3036E-06 | -9.9975E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -185.72 | mm | 1.49 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.65 | mm | 0.0066 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.977984). The patent means something else, or the number was misread.
