# Miniature camera lens, 4 elements, 1.97 mm, f/2.06

- lens: US9316809B2/embodiment-2
- source: US9316809B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.97
- f_number: 2.06
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.97 mm at f/2.06, with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.159 | air | stop |
| 2 | 0.75 | 0.408 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.164 | 0.154 | air | asphere |
| 4 | -2.6 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | -2.667 | 0.279 | air | asphere |
| 6 | -2.408 | 0.2 | 1.64 / 23.3 | element 3, asphere |
| 7 | 200 | 0.03 | air | asphere |
| 8 | 0.639 | 0.323 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.656 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.209 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1622 | 2.0541E-01 | 3.1207E+00 | -3.4148E+01 | 2.039E+02 | -5.9566E+02 | 6.3289E+02 | 0 |
| 3 | -88.051 | 1.0446E+00 | -1.5564E+01 | 1.5229E+02 | -1.1414E+03 | 4.3618E+03 | -6.6974E+03 | 0 |
| 4 | -11.617 | -5.5791E-01 | -1.2268E+01 | 1.5471E+02 | -1.3273E+03 | 5.9144E+03 | -9.8182E+03 | 0 |
| 5 | -19.029 | -1.3183E-01 | -8.6625E+00 | 7.9273E+01 | -4.0129E+02 | 1.1802E+03 | -1.0321E+03 | 0 |
| 6 | -90 | 2.1253E+00 | -2.3195E+01 | 1.6601E+02 | -9.1074E+02 | 3.0332E+03 | -5.5511E+03 | 4.1972E+03 |
| 7 | -90 | -6.9346E-01 | 9.0311E+00 | -5.1989E+01 | 1.4798E+02 | -2.4303E+02 | 2.1845E+02 | -8.2127E+01 |
| 8 | -8.8269 | -2.0133E+00 | 4.7408E+00 | -8.2378E+00 | 1.1518E+01 | -1.0634E+01 | 5.4211E+00 | -1.1478E+00 |
| 9 | -2.1659 | -2.1956E+00 | 5.6967E+00 | -1.1128E+01 | 1.4163E+01 | -1.0754E+01 | 4.3785E+00 | -7.3142E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.91 | mm | 0.0153 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1022.29 | mm | 8.18 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.72 | mm | 0.0298 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.88 | mm | 0.047 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 980.623): nearly powerless element (f2 1022.29);
  rounded table values give 980.6.
