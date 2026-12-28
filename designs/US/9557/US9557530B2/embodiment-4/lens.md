# Miniature camera lens, 6 elements, 3.53 mm, f/2.05

- lens: US9557530B2/embodiment-4
- source: US9557530B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.05
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.53 mm at f/2.05, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.254 | air | stop |
| 2 | 1.599 | 0.365 | 1.56 / 57.5 | element 1, asphere |
| 3 | 1.844 | 0.054 | air | asphere |
| 4 | 1.515 | 0.297 | 1.56 / 57.5 | element 2, asphere |
| 5 | 2.648 | 0.166 | air | asphere |
| 6 | 3.036 | 0.2 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.175 | 0.238 | air | asphere |
| 8 | 29.996 | 0.505 | 1.56 / 57.5 | element 4, asphere |
| 9 | -2.077 | 0.235 | air | asphere |
| 10 | -0.835 | 0.331 | 1.65 / 21.5 | element 5, asphere |
| 11 | -1.297 | 0.045 | air | asphere |
| 12 | 2.174 | 1.3 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.871 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.33936 | -1.1852E-02 | 4.9655E-02 | -1.374E-01 | 2.3744E-01 | -2.0792E-01 | 8.8034E-02 | 0 |
| 3 | -9.6136 | -5.9185E-03 | -2.6623E-02 | -2.1649E-01 | 5.1951E-01 | -2.638E-01 | -4.2912E-03 | 0 |
| 4 | -4.9363 | -2.6788E-02 | -4.0969E-02 | -2.8445E-01 | 2.6852E-01 | 5.3902E-01 | -5.5925E-01 | 0 |
| 5 | 6.1135 | -1.0288E-01 | -6.5521E-02 | -3.6841E-01 | 3.3276E-01 | 5.2193E-01 | -6.3457E-01 | 0 |
| 6 | 4.916 | -2.4599E-01 | 1.1104E-01 | -6.8215E-01 | 1.1415E+00 | -7.408E-01 | 1.3559E-01 | 0 |
| 7 | -11.171 | -3.1379E-02 | 1.1201E-01 | -6.0872E-01 | 1.3719E+00 | -1.355E+00 | 5.0344E-01 | 0 |
| 8 | -10.006 | -4.7421E-02 | -7.9729E-02 | 4.4855E-01 | -1.0172E+00 | 1.3776E+00 | -9.5887E-01 | 2.5678E-01 |
| 9 | -16.3 | -2.2405E-01 | 1.0426E-01 | -5.9253E-02 | 1.1709E-01 | -2.8073E-02 | -1.0998E-02 | 0 |
| 10 | -6.3675 | -3.4712E-01 | 7.6959E-01 | -1.4811E+00 | 2.1568E+00 | -1.755E+00 | 7.2638E-01 | -1.2146E-01 |
| 11 | -13.594 | -4.6838E-01 | 8.3997E-01 | -1.0218E+00 | 8.5166E-01 | -4.0679E-01 | 9.9283E-02 | -9.6821E-03 |
| 12 | -0.39202 | -4.6666E-01 | 4.6148E-01 | -4.0382E-01 | 2.3655E-01 | -7.9215E-02 | 1.3811E-02 | -9.7899E-04 |
| 13 | -4.562 | -7.8668E-02 | 3.4434E-02 | -1.1789E-02 | 2.4473E-03 | -2.9729E-04 | 1.8785E-05 | -4.4707E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.98 | mm | 0.112 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.78 | mm | 0.0462 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.18 | mm | 0.105 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.49 | mm | 0.0279 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.02 | mm | 0.0402 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 50.85 | mm | 0.407 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
