# Telephoto lens, 3 elements, 28.24 mm, f/3.53

- lens: US11467376B2/embodiment-7
- source: US11467376B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.24
- f_number: 3.53
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, imaging apparatus and electronic device". It has 3 elements and 2 aspheric surfaces. The
focal length is 28.24 mm at f/3.53, with a half field of 5.1 degrees.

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
- Half field: 5.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.29 | 2.131 | 1.85 / 32.3 | element 1 |
| 2 | -44.642 | 0.058 | air |  |
| 3 | -37.375 | 0.7 | 1.847 / 23.8 | element 2 |
| 4 | 9.781 | 1.321 | air |  |
| 5 | -8.165 | 0.917 | 1.587 / 28.3 | element 3, asphere |
| 6 | -7.29 | -0.66 | air | asphere |
| 7 | infinity | 5.66 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 9.699 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 7.074E-04 | -2.0485E-04 | 9.6562E-05 | -1.9283E-05 | 2.1112E-06 | -1.1916E-07 | 2.7052E-09 |
| 6 | 0 | 1.0163E-03 | -2.1348E-04 | 9.5609E-05 | -1.8725E-05 | 2.0179E-06 | -1.1211E-07 | 2.5069E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.24 | mm | 0.113 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.38 | mm | 0.067 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.09 | mm | 0.0727 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 83.48 | mm | 0.668 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
