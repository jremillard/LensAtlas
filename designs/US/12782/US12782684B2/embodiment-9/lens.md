# Telephoto lens, 4 elements, 22.373 mm, f/3.92

- lens: US12782684B2/embodiment-9
- source: US12782684B2
- example: Embodiment 9, TABLE-US-00017 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.373
- f_number: 3.92
- half_field_deg: 9.01
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 4 elements and 6 aspheric surfaces. The focal length is 22.373 mm at f/3.92, with a half field
of 9.01 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.01 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 4.2 | 2.27 | 1.487 / 70.4 | element 1 |
| 3 | 2506.644 | 1.723 | air |  |
| 4 | -9.109 | 0.997 | 1.614 / 25.9 | element 2, asphere |
| 5 | 7.106 | 1.1 | air | asphere |
| 6 | -169.209 | 0.95 | 1.66 / 20.4 | element 3, asphere |
| 7 | -10.05 | 0.6 | air | asphere |
| 8 | 30.621 | 0.87 | 1.544 / 56 | element 4, asphere |
| 9 | 11.883 | 2.42 | air | asphere |
| 10 | infinity | 0.21 | 1.518 / 64.2 |  |
| 11 | infinity | 7.857 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -6.21E-03 | 1.2E-03 | -4.68E-04 | 2.96E-04 | -1.09E-04 | 2E-05 | -1.45E-06 |
| 5 | 0 | -7.24E-03 | 1.54E-03 | -1.16E-03 | 8.59E-04 | -3.41E-04 | 6.66E-05 | -5.03E-06 |
| 6 | 0 | 1.12E-04 | -2.12E-05 | -3.96E-04 | 1.92E-04 | -6.66E-05 | 8.84E-06 | 0 |
| 7 | 0 | -2.13E-03 | 9.54E-04 | -2.09E-04 | -5.69E-05 | 3.62E-05 | -1.55E-05 | 4.85E-06 |
| 8 | 0 | -1.96E-02 | 5.4E-04 | 1.29E-03 | -8.66E-04 | 2.37E-04 | -2.3E-05 | 0 |
| 9 | 0 | -1.6E-02 | 2.12E-03 | -6.15E-04 | 1.51E-04 | -1.62E-05 | 4.28E-07 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -7.21E-07 | 4.1E-08 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.373 | mm | 0.0895 | printed | TABLE-US-00017 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.627 | mm | 0.069 | printed | TABLE-US-00017 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.342 | mm | 0.0507 | printed | TABLE-US-00017 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.132 | mm | 0.129 | printed | TABLE-US-00017 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -36.298 | mm | 0.29 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 10.487 | mm | 0.0419 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.01 deg | 3.58 | mm | 0.0716 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
