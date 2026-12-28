# Wide-angle lens, 7 elements, 1.23 mm, f/1.8

- lens: US10698180B2/embodiment-2
- source: US10698180B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.23
- f_number: 1.8
- half_field_deg: 83.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 7 elements and 10 aspheric surfaces. The focal
length is 1.23 mm at f/1.8, with a half field of 83.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 83.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.753 | 1.66 | 1.569 / 56.1 | element 1 |
| 2 | 4.383 | 2.799 | air |  |
| 3 | 28.497 | 1.07 | 1.544 / 55.9 | element 2, asphere |
| 4 | 1.361 | 1.837 | air | asphere |
| 5 | 11.344 | 3.144 | 1.639 / 23.5 | element 3, asphere |
| 6 | -5.801 | 0.176 | air | asphere |
| 7 | infinity | -0.126 | air | stop |
| 8 | -14.836 | 1.476 | 1.582 / 30.2 | element 4, asphere |
| 9 | -2 | 0.311 | air | asphere |
| 10 | -72.857 | 1.015 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.886 | 0.03 | 1.485 / 53.2 | element 6, asphere |
| 12 | 0.885 | 3.25 | 1.544 / 55.9 | element 7, asphere |
| 13 | -2.528 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.663 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 14.957 | -3.8869E-04 | -3.4566E-05 | 3.3615E-06 | -2.5003E-08 |
| 4 | -2.9502 | 8.6586E-02 | -2.4275E-02 | 6.3212E-03 | -7.3426E-04 |
| 5 | -90 | 1.9723E-04 | -2.4922E-03 | 7.1846E-04 | -3.9509E-04 |
| 6 | -90 | 1.5796E-01 | -7.5142E-02 | 1.0642E-02 | 0 |
| 8 | -29.235 | 2.3978E-01 | -1.331E-01 | 4.4597E-02 | -7.0651E-03 |
| 9 | -3.7583 | 2.1456E-02 | -1.2005E-02 | 1.338E-02 | -3.4111E-03 |
| 10 | 90 | 3.1067E-02 | -1.4102E-02 | 5.6563E-03 | -1.8197E-03 |
| 11 | -1.0682 | -1.4917E-01 | 1.0175E-01 | -3.2856E-02 | 3.4142E-03 |
| 12 | -1.3172 | -1.3131E-01 | 1.2528E-01 | -4.4072E-02 | 4.8467E-03 |
| 13 | -8.5029 | -3.4036E-02 | 1.3048E-02 | -3.0881E-03 | 2.9659E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.23 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.27 | mm | 0.0902 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.67 | mm | 0.0214 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.47 | mm | 0.0518 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.36 | mm | 0.0109 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
