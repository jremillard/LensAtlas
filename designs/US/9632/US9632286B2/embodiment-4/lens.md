# Miniature camera lens, 4 elements, 2.325 mm, f/2

- lens: US9632286B2/embodiment-4
- source: US9632286B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.325
- f_number: 2
- half_field_deg: 44.07
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.325 mm at
f/2, with a half field of 44.07 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.068 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04798 | air | stop |
| 2 | 1.65762 | 0.60657 | 1.544 / 56.09 | element 1, asphere |
| 3 | -37.99993 | 0.22443 | air | asphere |
| 4 | 11.47068 | 0.18046 | 1.642 / 22.46 | element 2, asphere |
| 5 | 4.75599 | 0.15882 | air | asphere |
| 6 | -0.94962 | 0.42324 | 1.544 / 56.09 | element 3, asphere |
| 7 | -0.70687 | 0.025 | air | asphere |
| 8 | 1.51309 | 0.57126 | 1.544 / 56.09 | element 4, asphere |
| 9 | 0.9 | 0.25806 | air | asphere |
| 10 | infinity | 0.22 | 1.517 / 64.13 |  |
| 11 | infinity | 0.67999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.8302854 | -1.765227E-01 | 9.834476E-01 | -6.643524E+00 | 1.7997E+01 | -1.945207E+01 | 0 | 0 |
| 3 | 48.81834 | -5.806911E-01 | 2.011327E+00 | -1.272646E+01 | 3.873696E+01 | -5.406364E+01 | 2.684134E+01 | 0 |
| 4 | 0 | -1.071184E+00 | 1.832236E+00 | -2.322934E+01 | 9.778167E+01 | -1.531875E+02 | 8.257803E+01 | 0 |
| 5 | -0.191248 | -3.020078E-01 | 9.194236E-02 | -3.651488E+00 | 1.355828E+01 | -1.595777E+01 | 6.015506E+00 | 0 |
| 6 | 0 | 1.096976E+00 | -3.43516E-01 | -1.571292E+00 | 2.444153E+00 | -6.334892E-01 | -4.743407E-02 | 0 |
| 7 | -3.82309 | -4.996979E-01 | 3.961761E-01 | -7.786261E-02 | 6.491055E+00 | -2.860788E+01 | 6.485186E+01 | -8.789851E+01 |
| 8 | 0 | -2.299544E-01 | -1.682606E+00 | 6.232887E+00 | -1.184832E+01 | 1.360466E+01 | -9.704043E+00 | 4.168711E+00 |
| 9 | -3.580216 | -3.274147E-01 | 2.892954E-01 | -1.179757E-01 | -6.171716E-02 | 9.763648E-02 | -4.829427E-02 | 1.112743E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 6.570013E+01 | -2.031346E+01 |
| 8 | -9.773318E-01 | 9.49094E-02 |
| 9 | -1.011352E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.325 | mm | 0.0093 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.926 | mm | 0.0234 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.679 | mm | 0.101 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.135 | mm | 0.0251 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.064 | mm | 0.0485 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -12.7896): patent's f2 is at the 555 nm reference
  wavelength, indices are d-line.
