# Miniature camera lens, 4 elements, 3.08 mm, f/2.85

- lens: US8405755B2/embodiment-3
- source: US8405755B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.08
- f_number: 2.85
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.08 mm at f/2.85, with a
half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.028 | air | stop |
| 2 | 1.58545 | 0.501 | 1.53 / 55.8 | element 1, asphere |
| 3 | -18.4162 | 0.573 | air | asphere |
| 4 | -0.89091 | 0.309 | 1.632 / 23.4 | element 2, asphere |
| 5 | -2.13532 | 0.1 | air | asphere |
| 6 | 4.3104 | 0.674 | 1.53 / 55.8 | element 3, asphere |
| 7 | -2.53232 | 0.176 | air | asphere |
| 8 | 0.94954 | 0.394 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.7415 | 0.55 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.13 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 0.122 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.96182 | -1.35894E-02 | -2.50349E-01 | 9.93674E-01 | -3.3905E+00 | 2.23286E+00 | 5.84747E+00 | -1.30277E+01 |
| 3 | 0 | -1.64202E-01 | -1.38641E-01 | -3.65356E-01 | 7.58137E-01 | -2.08728E+00 | 2.47794E+00 | -2.59358E+00 |
| 4 | -4.47015 | -8.90354E-01 | 1.88836E+00 | -3.61231E+00 | 5.85314E+00 | -5.91359E+00 | 4.30698E+00 | -2.81335E+00 |
| 5 | 0 | -3.02958E-01 | 9.17413E-01 | -1.37783E+00 | 1.83475E+00 | -1.44482E+00 | 6.4393E-01 | -1.46605E-01 |
| 6 | 5.45995 | -7.18824E-02 | 1.34612E-01 | -1.47122E-01 | 6.26038E-02 | 2.10354E-03 | -9.79566E-03 | 2.12813E-03 |
| 7 | 0 | 6.36671E-02 | 4.03373E-02 | -4.52628E-02 | 9.93237E-03 | 2.47722E-03 | -7.06908E-04 | -8.18869E-05 |
| 8 | -2.67293 | -2.2526E-01 | 1.22742E-01 | -5.83038E-02 | 1.83882E-02 | -2.78382E-03 | 1.44858E-04 | 1.48342E-06 |
| 9 | -2.49671 | -1.62265E-01 | 7.46981E-02 | -2.4853E-02 | 3.05261E-03 | 6.45337E-04 | -2.49317E-04 | 2.49209E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08 | mm | 0.0123 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.68 | mm | 0.0214 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.56 | mm | 0.148 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
