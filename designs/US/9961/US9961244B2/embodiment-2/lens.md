# Camera lens, 7 elements, 7.8 mm, f/1.6

- lens: US9961244B2/embodiment-2
- source: US9961244B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.8
- f_number: 1.6
- half_field_deg: 20.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing system, image
capturing device and electronic device". It has 7 elements and 4 aspheric surfaces. The focal length
is 7.8 mm at f/1.6, with a half field of 20.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 0.8 | 1.648 / 33.8 | element 1 |
| 2 | 6.79 | 2.17 | air |  |
| 3 | 11.849 | 2.07 | 1.804 / 46.5 | element 2 |
| 4 | infinity | 1.29 | air |  |
| 5 | infinity | -0.78 | air | stop |
| 6 | 6.429 | 2.35 | 1.729 / 54.7 | element 3 |
| 7 | -99.548 | 2.77 | air |  |
| 8 | -6.97 | 0.8 | 1.785 / 25.7 | element 4 |
| 9 | 5.498 | 3.1 | 1.804 / 46.5 | element 5 |
| 10 | -7.261 | 0.1 | air |  |
| 11 | 6.437 | 0.8 | 1.639 / 23.5 | element 6, asphere |
| 12 | 4.207 | 0.632 | air | asphere |
| 13 | 2.992 | 0.8 | 1.639 / 23.5 | element 7, asphere |
| 14 | 3.147 | 1 | air | asphere |
| 15 | infinity | 0.7 | 1.517 / 64.2 |  |
| 16 | infinity | 0.853 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | -14.374 | -6.862E-04 | -1.0764E-03 | -5.5923E-06 | 1.7851E-05 | -4.1626E-06 | 2.6656E-07 |
| 12 | 0.4447 | -1.9747E-02 | 1.385E-03 | -2.9421E-04 | 2.4304E-05 | -7.095E-07 | 6.1546E-20 |
| 13 | -4.1253 | -9.6817E-03 | -1.4403E-03 | 2.6698E-04 | -1.0006E-05 | 4.0083E-15 | 4.6237E-17 |
| 14 | -0.24137 | -2.3908E-02 | 2.1377E-04 | 1.2391E-04 | -7.6044E-06 | -2.12E-17 | -2.6657E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.63 | mm | 0.085 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.73 | mm | 0.118 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.36 | mm | 0.0669 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.81 | mm | 0.0305 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.36 | mm | 0.0349 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -22.09 | mm | 0.177 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 31.57 | mm | 0.253 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
