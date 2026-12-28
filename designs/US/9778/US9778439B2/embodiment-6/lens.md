# Miniature camera lens, 3 elements, 1.377 mm, f/2.2

- lens: US9778439B2/embodiment-6
- source: US9778439B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.377
- f_number: 2.2
- half_field_deg: 42.97
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 1.377 mm at
f/2.2, with a half field of 42.97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1699.7 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.965 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01538 | air | stop |
| 2 | 0.99946 | 0.4573 | 1.544 / 56.09 | element 1, asphere |
| 3 | -1.1686 | 0.19045 | air | asphere |
| 4 | -0.25709 | 0.13506 | 1.642 / 22.46 | element 2, asphere |
| 5 | -0.38562 | 0.01416 | air | asphere |
| 6 | 0.97546 | 0.56104 | 1.544 / 56.09 | element 3, asphere |
| 7 | 1.37305 | 0.07384 | air | asphere |
| 8 | infinity | 0.12465 | 1.517 / 64.13 |  |
| 9 | infinity | 0.38525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1110676 | -7.777283E-01 | 9.284607E+00 | -3.220373E+02 | 3.948275E+03 | -1.21094E+04 | -2.741079E+05 | 3.28017E+06 |
| 3 | -49.13818 | -5.903434E+00 | 6.822082E+01 | -1.122836E+03 | 1.281233E+04 | -8.266124E+04 | 2.729844E+05 | -3.636673E+05 |
| 4 | -3.233806 | -1.01084E+01 | 1.376425E+02 | -4.899302E+02 | -2.040256E+03 | 3.271959E+04 | -1.990539E+05 | 6.940099E+05 |
| 5 | -2.778199 | -4.870049E+00 | 9.27163E+01 | -8.091214E+02 | 6.865803E+03 | -4.071413E+04 | 1.376721E+05 | -2.386238E+05 |
| 6 | -59.22462 | -5.911731E-01 | 8.256159E+00 | -1.581175E+02 | 1.501177E+03 | -8.705582E+03 | 3.102656E+04 | -6.421165E+04 |
| 7 | -5.226612 | -1.097345E+00 | 4.22037E+00 | -1.423107E+01 | 3.088007E+01 | -4.231811E+01 | 3.389354E+01 | -1.419487E+01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.301966E+07 | 1.330408E+07 |
| 3 | 4.434106E+03 | -7.527641E+03 |
| 4 | -1.236418E+06 | 7.54285E+05 |
| 5 | 1.855731E+05 | -7.965808E+04 |
| 6 | 6.634256E+04 | -2.216931E+04 |
| 7 | 2.886692E+00 | -6.863467E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.377 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.066 | mm | 0.00853 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.029 | mm | 0.0162 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.119 | mm | 0.033 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.965 deg | 1.285 | mm | 0.0257 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
