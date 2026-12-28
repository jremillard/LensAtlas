# Camera lens, 5 elements, 10.68 mm, f/2.81

- lens: US9989741B1/embodiment-5
- source: US9989741B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.68
- f_number: 2.81
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 10.68 mm at f/2.81, with a half field of 15.1 degrees.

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
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.419 | air | stop |
| 2 | 3.982 | 1.991 | 1.545 / 56.1 | element 1, asphere |
| 3 | -7.313 | 0.178 | air | asphere |
| 4 | -3.802 | 1.914 | 1.639 / 23.3 | element 2, asphere |
| 5 | -11.657 | 0.05 | air | asphere |
| 6 | 15.02 | 0.445 | 1.544 / 56 | element 3, asphere |
| 7 | 21.022 | 0.05 | air | asphere |
| 8 | 3.072 | 0.729 | 1.614 / 26 | element 4, asphere |
| 9 | 2.798 | 0.353 | air | asphere |
| 10 | infinity | 0.506 | air |  |
| 11 | -15.846 | 0.453 | 1.544 / 56 | element 5, asphere |
| 12 | 14.574 | 1.2 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 3.009 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.16306 | -2.8449E-03 | 9.3771E-04 | -1.2018E-03 | 5.9818E-04 | -1.6594E-04 | 2.2056E-05 | -1.0417E-06 |
| 3 | -6.5048 | 8.4413E-03 | 5.9927E-03 | -1.5029E-02 | 1.3054E-02 | -6.1286E-03 | 1.4452E-03 | -1.3273E-04 |
| 4 | -0.6018 | 3.0556E-02 | -8.8341E-04 | -1.1851E-02 | 1.2065E-02 | -6.0838E-03 | 1.5131E-03 | -1.4556E-04 |
| 5 | 8.7117 | 2.1891E-02 | -2.2684E-02 | 2.3768E-02 | -1.2916E-02 | 2.7325E-03 | 1.5054E-05 | -4.7047E-05 |
| 6 | 67.506 | 1.7188E-03 | -3.1438E-02 | 5.5686E-02 | -4.1674E-02 | 1.5667E-02 | -2.9405E-03 | 2.3015E-04 |
| 7 | 20.606 | -1.8644E-02 | -3.1776E-03 | 3.3492E-02 | -4.8637E-02 | 3.0723E-02 | -8.9863E-03 | 1.0013E-03 |
| 8 | -3.0486 | -8.9955E-03 | 1.9886E-03 | 1.3768E-02 | -3.3363E-02 | 2.3668E-02 | -6.7585E-03 | 6.575E-04 |
| 9 | -2.7097 | -1.8292E-02 | 2.1453E-02 | -2.7654E-02 | 2.1517E-02 | -1.3864E-02 | 6.288E-03 | -1.1314E-03 |
| 11 | 67.06 | -1.0171E-01 | 1.8107E-03 | 2.8457E-02 | -3.1515E-02 | 1.3982E-02 | -2.1339E-03 | 2.5833E-05 |
| 12 | -30.962 | -8.0471E-02 | 1.7947E-02 | 3.6181E-03 | -7.9403E-03 | 4.237E-03 | -1.0011E-03 | 8.8257E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.68 | mm | 0.0427 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.04 | mm | 0.0403 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.76 | mm | 0.0781 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 94.24 | mm | 0.754 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5542.47 | mm | 44.3 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.88 | mm | 0.111 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 4207.55): element 4 is nearly powerless (f 5542), so
  rounding of the printed radii changes it by thousands.
