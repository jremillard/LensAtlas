# Telephoto lens, 4 elements, 28.51 mm, f/3.56

- lens: US11467376B2/embodiment-3
- source: US11467376B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.51
- f_number: 3.56
- half_field_deg: 5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, imaging apparatus and electronic device". It has 4 elements and 2 aspheric surfaces. The
focal length is 28.51 mm at f/3.56, with a half field of 5 degrees.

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
- Half field: 5.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.299 | 2.14 | 1.835 / 42.7 | element 1 |
| 2 | 13.445 | 0.05 | 1.485 / 53.2 | element 2 |
| 3 | 13.445 | 0.984 | 1.847 / 23.8 | element 3 |
| 4 | 6.881 | 1.188 | air |  |
| 5 | -29.775 | 1.256 | 1.497 / 81.3 | element 4, asphere |
| 6 | -12.194 | -0.471 | air | asphere |
| 7 | infinity | 5.471 | air | stop |
| 8 | infinity | 13.007 | 1.741 / 52.7 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 8.634 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -1.2064E-03 | -1.8962E-06 | 4.6904E-06 | -9.7443E-07 | 1.4688E-07 | -1.062E-08 | 3.0104E-10 |
| 6 | 0 | -6.9143E-04 | -2.1176E-05 | 1.3651E-05 | -2.6511E-06 | 3.1621E-07 | -1.9557E-08 | 4.9278E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.51 | mm | 0.114 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16.51 | mm | 0.132 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.87 | mm | 0.143 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 40.59 | mm | 0.325 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
