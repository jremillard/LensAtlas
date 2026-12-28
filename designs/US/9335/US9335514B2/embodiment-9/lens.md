# Miniature camera lens, 5 elements, 1.43 mm, f/2.25

- lens: US9335514B2/embodiment-9
- source: US9335514B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.43
- f_number: 2.25
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 1.43 mm at f/2.25, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.694 | 0.533 | 1.633 / 23.4 | element 1, asphere |
| 2 | 64.803 | 0.346 | air | asphere |
| 3 | infinity | 0.012 | air | stop |
| 4 | -12.296 | 0.366 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.029 | 0.048 | air | asphere |
| 6 | -2.841 | 0.23 | 1.633 / 23.4 | element 3, asphere |
| 7 | 3.382 | 0.045 | air | asphere |
| 8 | -3.12 | 0.569 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.566 | 0.146 | air | asphere |
| 10 | 0.791 | 0.28 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.416 | 0.375 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 2.1338E-01 | -2.2191E-02 | -1.7331E-01 | 5.8305E-01 | -6.9807E-01 | 3.8828E-01 | -5.7847E-02 |
| 2 | -90 | 3.7895E-01 | 2.6806E+00 | -3.2104E+01 | 1.9125E+02 | -6.0991E+02 | 1.0086E+03 | -6.6967E+02 |
| 4 | 72.071 | -1.3414E-01 | 1.4257E+00 | 1.9769E+01 | -3.3005E+03 | 6.6783E+04 | -5.6992E+05 | 1.7726E+06 |
| 5 | -3.5963 | -2.9036E+00 | 1.1641E+01 | -8.7012E+01 | 6.9259E+02 | -6.3783E+03 | 3.0845E+04 | -5.4156E+04 |
| 6 | 37.895 | -3.8744E+00 | 1.1077E+01 | -4.419E+01 | 1.9954E+02 | -2.2712E+03 | 1.1732E+04 | -9.8157E+03 |
| 7 | -29.174 | -6.4588E-01 | -2.6943E+00 | 5.8189E+00 | -2.7108E+00 | -2.4686E+00 | 5.6402E+00 | 4.8087E+01 |
| 8 | 9.7312 | 1.4797E+00 | -7.897E+00 | 1.0125E+01 | 4.9749E+01 | -1.8715E+02 | 2.4826E+02 | -1.2208E+02 |
| 9 | -4.504 | -2.4115E+00 | 1.1793E+01 | -4.2653E+01 | 9.4638E+01 | -9.8679E+01 | 3.6508E+01 | 2.6815E+00 |
| 10 | -10.451 | -7.7383E-01 | 7.1059E-01 | -2.2067E+00 | 6.3882E+00 | -9.0855E+00 | 6.6873E+00 | -2.0385E+00 |
| 11 | -3.4181 | -7.2597E-01 | 1.2643E+00 | -2.3593E+00 | 3.299E+00 | -2.8876E+00 | 1.3791E+00 | -2.7242E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.43 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.75 | mm | 0.11 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.04 | mm | 0.0163 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.41 | mm | 0.0193 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.18 | mm | 0.00944 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.21 | mm | 0.0177 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
