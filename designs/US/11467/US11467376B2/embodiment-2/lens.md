# Telephoto lens, 3 elements, 27.06 mm, f/3.4

- lens: US11467376B2/embodiment-2
- source: US11467376B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.06
- f_number: 3.4
- half_field_deg: 5.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, imaging apparatus and electronic device". It has 3 elements and 4 aspheric surfaces. The
focal length is 27.06 mm at f/3.4, with a half field of 5.3 degrees.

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
- Half field: 5.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.749 | air | stop |
| 2 | 10.793 | 2.886 | 1.85 / 32.3 | element 1 |
| 3 | infinity | 0.345 | air |  |
| 4 | -43.535 | 0.5 | 1.669 / 19.5 | element 2, asphere |
| 5 | 13.794 | 1.554 | air | asphere |
| 6 | -6.66 | 0.859 | 1.544 / 56 | element 3, asphere |
| 7 | -5.809 | -0.566 | air | asphere |
| 8 | infinity | 5.566 | air |  |
| 9 | infinity | 13.007 | 1.729 / 54.7 |  |
| 10 | infinity | 1 | air |  |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 8.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 6.5186E-05 | -2.8624E-05 | 1.4389E-05 | -2.1419E-06 | 1.2771E-07 | -2.88E-09 | 0 |
| 5 | 0 | -1.1384E-04 | -6.3809E-05 | 2.2786E-05 | -2.5968E-06 | 1.0293E-07 | -1.2333E-09 | 0 |
| 6 | 0 | -1.2073E-03 | -5.7425E-05 | 1.0022E-05 | 3.543E-06 | -7.2233E-07 | 4.9945E-08 | -1.1579E-09 |
| 7 | 0 | -4.4688E-04 | -1.0446E-05 | 3.1241E-06 | 2.0311E-06 | -3.4905E-07 | 2.2514E-08 | -4.7601E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.06 | mm | 0.108 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.69 | mm | 0.102 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.6 | mm | 0.125 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 61.62 | mm | 0.493 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
