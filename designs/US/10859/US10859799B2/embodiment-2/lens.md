# Camera lens, 3 elements, 11.066 mm, f/1.4

- lens: US10859799B2/embodiment-2
- source: US10859799B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.066
- f_number: 1.4
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 11.066 mm at
f/1.4, with a half field of 15 degrees.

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
- Half field: 15.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5 | air | stop |
| 2 | 6.553797535 | 1.5 | 1.544 / 55.96 | element 1, asphere |
| 3 | 25.41388915 | 4.509 | air | asphere |
| 4 | -9.470359761 | 1.5 | 1.544 / 55.96 | element 2, asphere |
| 5 | -4.478014782 | 0.823 | air | asphere |
| 6 | 3.599152587 | 1.007 | 1.643 / 22.47 | element 3, asphere |
| 7 | 2.497371944 | 3.361 | air | asphere |
| 8 | infinity | 0.5 | 1.517 / 64.13 |  |
| 9 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3377906 | -3.122931E-04 | 3.040832E-05 | -3.749404E-06 | 6.046488E-08 | 1.097245E-08 | -7.561513E-10 | 0 |
| 3 | 0 | 4.645587E-04 | 4.845451E-05 | -8.736744E-06 | 8.594147E-07 | -4.476805E-08 | 5.973027E-10 | 0 |
| 4 | 0 | 6.369324E-03 | -5.530791E-04 | 6.427801E-05 | -5.5025E-06 | 2.810843E-07 | -5.64989E-09 | 0 |
| 5 | 0 | 1.015045E-02 | -1.165809E-03 | 1.62432E-04 | -1.430891E-05 | 7.200603E-07 | -1.416464E-08 | 0 |
| 6 | 0 | -8.045464E-03 | -7.234379E-04 | -3.489032E-05 | 2.328485E-05 | -3.867973E-06 | 3.064034E-07 | -9.884893E-09 |
| 7 | -0.6890513 | -1.719708E-02 | 8.231878E-04 | -2.7191E-04 | 5.747536E-05 | -6.54336E-06 | 3.967364E-07 | -1.010512E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.0661 | mm | 0.0443 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.739 | mm | 0.126 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.072 | mm | 0.113 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.658 | mm | 0.157 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
