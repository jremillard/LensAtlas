# Wide-angle lens, 5 elements, 3.33 mm, f/1.9

- lens: US10162154B2/embodiment-3
- source: US10162154B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 1.9
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.33 mm at f/1.9,
with a half field of 50 degrees.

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
- Half field: 49.9993 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop |
| 2 | 2.520032702 | 0.495 | 1.515 / 56.55 | element 1, asphere |
| 3 | 9.097839162 | 0 | air | asphere |
| 4 | infinity | 0.243 | air |  |
| 5 | 4.804975464 | 0.2 | 1.642 / 22.46 | element 2, asphere |
| 6 | 2.791049568 | 0.112 | air | asphere |
| 7 | 8.540751542 | 0.448 | 1.545 / 55.96 | element 3, asphere |
| 8 | -11.02829187 | 0.488 | air | asphere |
| 9 | -2.669341928 | 0.635 | 1.545 / 55.96 | element 4, asphere |
| 10 | -0.833183905 | 0.1 | air | asphere |
| 11 | 2.766005995 | 0.5 | 1.545 / 55.96 | element 5, asphere |
| 12 | 0.79057641 | 0.676 | air | asphere |
| 13 | infinity | 0.42 | 1.517 / 64.13 |  |
| 14 | infinity | 0.634 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.30628 | 1.105486E-01 | -3.866069E-01 | 1.183991E+00 | -2.298417E+00 | 2.360876E+00 | -1.128988E+00 | 1.311908E-01 |
| 3 | -89.94551 | -1.006015E-01 | 2.106329E-01 | -1.019534E+00 | 2.228731E+00 | -2.879277E+00 | 1.977056E+00 | -5.691531E-01 |
| 5 | -89.99811 | -1.410183E-01 | 2.059967E-01 | -1.483946E+00 | 3.537102E+00 | -4.487889E+00 | 2.93268E+00 | -7.756046E-01 |
| 6 | -34.55243 | -6.989857E-02 | 2.960986E-01 | -1.074343E+00 | 1.836317E+00 | -1.660523E+00 | 7.589501E-01 | -1.394244E-01 |
| 7 | -13.85066 | -2.106212E-01 | 6.385043E-01 | -1.195188E+00 | 1.449656E+00 | -1.06801E+00 | 4.250277E-01 | -6.91646E-02 |
| 8 | -90 | -1.89046E-01 | 2.8869E-01 | -4.661376E-01 | 5.571707E-01 | -4.295156E-01 | 1.844624E-01 | -3.189529E-02 |
| 9 | 1.040852 | -2.203427E-01 | 3.599544E-01 | -5.737446E-01 | 5.964539E-01 | -3.391598E-01 | 1.039528E-01 | -1.376878E-02 |
| 10 | -1.878229 | 6.848724E-03 | -1.205319E-01 | 1.660731E-01 | -2.032051E-01 | 1.556683E-01 | -5.383982E-02 | 6.693723E-03 |
| 11 | -89.99966 | 8.467377E-02 | -1.16443E-01 | 6.574057E-02 | -2.139996E-02 | 3.901403E-03 | -3.665611E-04 | 1.384566E-05 |
| 12 | -4.85726 | -1.834307E-02 | -7.76352E-03 | 5.59923E-03 | -1.59395E-03 | 2.261632E-04 | -1.587562E-05 | 4.330542E-07 |

| surface | A18 |
|---|---|
| 2 | 5.170214E-05 |
| 3 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3299 | mm | 0.0133 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.583 | mm | 0.0527 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.7 | mm | 0.0856 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.883 | mm | 0.0711 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.976 | mm | 0.0158 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.225 | mm | 0.0178 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -10.7914): printed focal lengths are computed at the
  555 nm reference wavelength; the V=22.46 index is a d-line value.
