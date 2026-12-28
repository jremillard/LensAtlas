# Wide-angle lens, 10 elements, 6.51 mm, f/1.53

- lens: US12210139B2/embodiment-7
- source: US12210139B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.51
- f_number: 1.53
- half_field_deg: 48.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system and
image capturing unit". It has 10 elements and 4 aspheric surfaces. The focal length is 6.51 mm at
f/1.53, with a half field of 48.7 degrees.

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
- Half field: 48.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.5078 | 0.7 | 1.693 / 53.2 | element 1, asphere |
| 2 | 6.2192 | 1.273 | air | asphere |
| 3 | 20.1069 | 2.617 | 1.923 / 18.9 | element 2 |
| 4 | 17.0885 | 0.231 | air |  |
| 5 | infinity | 0.351 | air | stop |
| 6 | -14.09 | 1.691 | 1.702 / 41.1 | element 3 |
| 7 | 43.1611 | 0.005 | 1.514 / 38.8 | element 4 |
| 8 | 43.1611 | 2.285 | 1.772 / 49.6 | element 5 |
| 9 | -10.0657 | 0.821 | air |  |
| 10 | infinity | -0.721 | air |  |
| 11 | 17.1449 | 4.57 | 1.697 / 55.5 | element 6, asphere |
| 12 | -7.6073 | 0.1 | air | asphere |
| 13 | 37.772 | 4.43 | 1.729 / 54.7 | element 7 |
| 14 | -7.5545 | 0.005 | 1.514 / 38.8 | element 8 |
| 15 | -7.5545 | 0.7 | 1.755 / 27.5 | element 9 |
| 16 | 8.8614 | 2.187 | air |  |
| 17 | 9.9513 | 3.629 | 1.729 / 54.7 | element 10 |
| 18 | 24.9641 | 1.5 | air |  |
| 19 | infinity | 0.9 | 1.517 / 64.2 |  |
| 20 | infinity | 0.722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 13.3586 | 3.01357E-03 | -2.70247E-04 | 1.43866E-05 | -4.18729E-07 | 5.09436E-09 |
| 2 | -0.326032 | 4.57977E-03 | -9.54917E-05 | -1.161E-05 | 2.14976E-06 | -5.67885E-08 |
| 11 | 4.59558 | -3.39455E-04 | 9.40572E-07 | -8.05622E-08 | 2.02512E-09 | -2.41843E-11 |
| 12 | -0.13339 | 2.49727E-04 | 5.21954E-08 | 1.2262E-07 | -3.44513E-09 | 6.07674E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.51 | mm | 0.026 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.63 | mm | 0.077 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -211.26 | mm | 1.69 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.96 | mm | 0.12 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.77 | mm | 0.0862 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.18 | mm | 0.0654 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 9 | mm | 0.072 | printed | TABLE-US-00018 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.3 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 20.59 | mm | 0.165 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
