# Miniature camera lens, 3 elements, 2.43 mm, f/2.2

- lens: US9778439B2/embodiment-3
- source: US9778439B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.43
- f_number: 2.2
- half_field_deg: 42.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.43 mm at
f/2.2, with a half field of 42.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.879 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01903 | air | stop |
| 2 | 1.77438 | 0.78199 | 1.544 / 56.09 | element 1, asphere |
| 3 | -2.11103 | 0.34773 | air | asphere |
| 4 | -0.45618 | 0.23565 | 1.642 / 22.46 | element 2, asphere |
| 5 | -0.67549 | 0.025 | air | asphere |
| 6 | 1.77149 | 0.99826 | 1.544 / 56.09 | element 3, asphere |
| 7 | 2.48171 | 0.13043 | air | asphere |
| 8 | infinity | 0.22 | 1.517 / 64.13 |  |
| 9 | infinity | 0.67996 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.9100856 | -1.801374E-01 | 6.376915E-01 | -6.576845E+00 | 2.242705E+01 | -4.461228E+00 | -2.285404E+02 | 7.124592E+02 |
| 3 | -49.63694 | -1.038543E+00 | 3.667163E+00 | -1.944603E+01 | 7.113422E+01 | -1.464612E+02 | 1.538951E+02 | -6.522862E+01 |
| 4 | -3.251183 | -1.873186E+00 | 8.095096E+00 | -8.99921E+00 | -1.274942E+01 | 6.328323E+01 | -1.229436E+02 | 1.378258E+02 |
| 5 | -2.830111 | -9.295677E-01 | 5.651559E+00 | -1.621204E+01 | 4.456285E+01 | -8.398777E+01 | 8.961851E+01 | -4.881738E+01 |
| 6 | -61.99993 | -1.044794E-01 | 6.230933E-01 | -3.754133E+00 | 1.108071E+01 | -1.962419E+01 | 2.121992E+01 | -1.334207E+01 |
| 7 | -4.519939 | -1.980745E-01 | 2.466331E-01 | -2.752862E-01 | 1.967775E-01 | -8.753474E-02 | 2.241757E-02 | -2.946172E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -8.317305E+02 | 2.728246E+02 |
| 3 | 2.832625E-01 | -1.543681E-01 |
| 4 | -7.898571E+01 | 1.5468E+01 |
| 5 | 1.18549E+01 | -1.633535E+00 |
| 6 | 4.23814E+00 | -4.546224E-01 |
| 7 | 1.844096E-04 | -1.40748E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.901 | mm | 0.0152 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.756 | mm | 0.03 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.571 | mm | 0.0606 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.879 deg | 2.268 | mm | 0.0454 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
