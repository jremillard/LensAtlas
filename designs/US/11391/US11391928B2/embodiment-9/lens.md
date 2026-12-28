# Telephoto lens, 6 elements, 30.01 mm, f/3.52

- lens: US11391928B2/embodiment-9
- source: US11391928B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.01
- f_number: 3.52
- half_field_deg: 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 30.01 mm at f/3.52, with a half field of 7.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.32 | air |  |
| 2 | 7.418 | 3.8 | 1.62 / 60.4 | element 1 |
| 3 | 29.57 | 0.317 | air |  |
| 4 | infinity | -0.089 | air | stop |
| 5 | 14.634 | 1 | 1.639 / 23.5 | element 2, asphere |
| 6 | 6.796 | 0.299 | air | asphere |
| 7 | 12.078 | 0.635 | 1.534 / 55.9 | element 3, asphere |
| 8 | 18.818 | 0.331 | air | asphere |
| 9 | 16.612 | 0.5 | 1.639 / 23.5 | element 4, asphere |
| 10 | 6.639 | 1.199 | air | asphere |
| 11 | -38.203 | 1 | 1.669 / 19.5 | element 5, asphere |
| 12 | -8.999 | 0.271 | air | asphere |
| 13 | 9.827 | 0.6 | 1.639 / 23.5 | element 6, asphere |
| 14 | 7.301 | 2 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 15.928 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | -9.3168 | -2.0103E-04 | -2.1437E-05 | 3.0138E-06 | -2.0884E-07 | 7.5712E-10 | 2.2557E-10 | 0 |
| 6 | 2.0256 | -7.1214E-04 | -1.012E-04 | 2.0212E-05 | -4.3995E-06 | 4.6562E-07 | -1.9135E-08 | 0 |
| 7 | 9.9611 | 9.1897E-04 | -2.3568E-04 | 5.7824E-05 | -1.1799E-05 | 1.2969E-06 | -4.8405E-08 | 0 |
| 8 | 25.161 | 1.7687E-03 | -2.0423E-04 | 4.1453E-05 | -7.3996E-06 | 8.1526E-07 | -2.4669E-08 | 0 |
| 9 | -1.8089 | 1.6192E-04 | 1.878E-05 | -5.0615E-07 | 4.2086E-08 | 0 | 0 | 0 |
| 10 | 0.070049 | -1.9027E-04 | -1.7497E-05 | -8.955E-07 | -2.095E-07 | 0 | 0 | 0 |
| 11 | -5 | 3.9639E-03 | -5.6959E-04 | 7.1826E-05 | -1.0664E-05 | 9.9206E-07 | -4.8587E-08 | 1.1222E-09 |
| 12 | -2.3303 | 2.3993E-03 | -5.8785E-04 | 8.9376E-05 | -1.3456E-05 | 1.2508E-06 | -6.3314E-08 | 1.4808E-09 |
| 13 | -20.071 | -6.3323E-03 | 1.6842E-04 | 2.4204E-05 | -6.6649E-06 | 6.4696E-07 | -2.9053E-08 | 5.9172E-10 |
| 14 | -13.87 | -5.6886E-03 | 4.0525E-04 | -3.3668E-05 | 2.1584E-06 | -1.2889E-07 | 6.8796E-09 | -1.5533E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.01 | mm | 0.12 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.98 | mm | 0.12 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.91 | mm | 0.167 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 61.16 | mm | 0.489 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.66 | mm | 0.141 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.36 | mm | 0.139 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -49 | mm | 0.392 | printed | TABLE-US-00024 or the text next to it |
| ih | image height of the chief ray, magnitude | 7.7 deg | 4.06 | mm | 0.0812 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
