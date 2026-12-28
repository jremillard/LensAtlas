# Telephoto lens, 5 elements, 19.24 mm, f/2.95

- lens: US12078787B2/embodiment-4
- source: US12078787B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.24
- f_number: 2.95
- half_field_deg: 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 19.24 mm at
f/2.95, with a half field of 10.2 degrees.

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
- Half field: 10.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.868 | air | stop |
| 2 | 6.411 | 1.056 | 1.545 / 56.1 | element 1, asphere |
| 3 | 160.181 | 0.08 | air | asphere |
| 4 | 13.949 | 0.814 | 1.544 / 56 | element 2, asphere |
| 5 | 219.007 | 0.498 | air | asphere |
| 6 | 14.425 | 1.4 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.845 | 1.781 | air | asphere |
| 8 | -3.394 | 1.143 | 1.544 / 56 | element 4, asphere |
| 9 | -3.554 | 0.1 | air | asphere |
| 10 | 16.417 | 0.428 | 1.66 / 20.4 | element 5, asphere |
| 11 | 27.684 | 11 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 1.183 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.4153 | -1.4188E-04 | 8.5933E-05 | -2.0634E-05 | 2.7273E-06 | -1.8222E-07 | 5.6955E-09 |
| 3 | -2.8651 | -4.8871E-04 | -9.8867E-05 | 5.1372E-05 | -6.9734E-06 | 4.2198E-07 | -9.7872E-09 |
| 4 | -2.3291 | 5.6722E-04 | -4.1412E-04 | 1.305E-04 | -1.7419E-05 | 1.0609E-06 | -2.7333E-08 |
| 5 | -73.077 | -3.1324E-04 | 3.2941E-04 | -7.2856E-05 | 5.8973E-06 | -1.8552E-07 | -9.0669E-11 |
| 6 | -47.38 | -2.9024E-03 | 1.1734E-03 | -3.2328E-04 | 4.2856E-05 | -2.6429E-06 | 6.281E-08 |
| 7 | -0.65037 | -5.053E-03 | 1.656E-03 | -5.2122E-04 | 8.2463E-05 | -5.7864E-06 | 1.5143E-07 |
| 8 | -0.037084 | 6.2634E-03 | 6.3183E-04 | -2.9604E-04 | 6.0724E-05 | -5.1203E-06 | 1.6424E-07 |
| 9 | -2.4486 | 5.674E-04 | 1.5827E-04 | -7.8562E-05 | 1.811E-05 | -1.674E-06 | 5.1814E-08 |
| 10 | 20.05 | -8.1147E-03 | 9.4797E-04 | -2.2005E-05 | -8.1191E-06 | 8.6222E-07 | -3.0132E-08 |
| 11 | -10.063 | -9.9879E-03 | 1.4485E-03 | -1.2179E-04 | 5.1039E-06 | -2.1381E-08 | -4.9797E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.24 | mm | 0.077 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.23 | mm | 0.0978 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 27.35 | mm | 0.219 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.66 | mm | 0.0693 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 91.32 | mm | 0.731 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 60.22 | mm | 0.482 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
