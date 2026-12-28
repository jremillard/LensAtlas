# Miniature camera lens, 4 elements, 3.01 mm, f/2.9

- lens: US8422146B1/embodiment-10
- source: US8422146B1
- example: Embodiment 10, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- f_number: 2.9
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 3.01 mm at f/2.9, with a half field of 36.3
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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.92492 | 0.378 | 1.543 / 56.5 | element 1, asphere |
| 2 | -13.4228 | 0.015 | air | asphere |
| 3 | infinity | 0.425 | air | stop |
| 4 | -3.9879 | 0.2 | 1.614 / 25.6 | element 2, asphere |
| 5 | 21.9298 | 0.194 | air | asphere |
| 6 | -2.6301 | 0.944 | 1.514 / 56.8 | element 3, asphere |
| 7 | -0.65626 | 0.242 | air | asphere |
| 8 | -17.1601 | 0.36 | 1.534 / 55.1 | element 4, asphere |
| 9 | 0.96496 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.701 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -28.5857 | 4.00739E-01 | -1.14666E+00 | 1.84688E+00 | -2.36072E+00 | 1.05683E+00 | -2.66877E-01 |
| 2 | -22.336 | -9.68927E-02 | -1.00285E-01 | -1.05269E+00 | 4.0056E+00 | -7.41587E+00 | 5.5252E+00 |
| 4 | 0.112 | -2.70751E-01 | 1.29048E+00 | -1.07946E+01 | 4.20106E+01 | -8.60602E+01 | 7.18554E+01 |
| 5 | -18.325 | 3.01513E-02 | -4.99456E-01 | 2.83453E+00 | -8.4586E+00 | 1.18115E+01 | -6.38511E+00 |
| 6 | 7.77428 | 5.70846E-03 | 6.17317E-01 | -1.75823E+00 | 5.23291E+00 | -7.33073E+00 | 3.84643E+00 |
| 7 | -3.86058 | -5.67018E-01 | 1.10085E+00 | -1.54382E+00 | 1.25384E+00 | -3.02586E-01 | -4.7555E-02 |
| 8 | -17.732 | -5.05183E-02 | -1.00421E-02 | 4.32197E-02 | -2.29544E-02 | 5.25084E-03 | -4.95588E-04 |
| 9 | -7.81679 | -1.39302E-01 | 7.91165E-02 | -3.70996E-02 | 1.06012E-02 | -1.51944E-03 | 6.88085E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.012 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.48 | mm | 0.0438 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.7 | mm | 0.051 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
