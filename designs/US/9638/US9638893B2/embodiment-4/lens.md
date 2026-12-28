# Miniature camera lens, 3 elements, 2.222 mm, f/2.219

- lens: US9638893B2/embodiment-4
- source: US9638893B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.222
- f_number: 2.219
- half_field_deg: 38.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.222 mm at
f/2.22, with a half field of 38.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop |
| 2 | 1.487055626 | 1.01 | 1.515 / 56.55 | element 1, asphere |
| 3 | -1.505076076 | 0.249 | air | asphere |
| 4 | -0.36069489 | 0.2 | 1.642 / 22.46 | element 2, asphere |
| 5 | -0.542912208 | 0.04 | air | asphere |
| 6 | 1.281652065 | 0.81 | 1.515 / 56.55 | element 3, asphere |
| 7 | 1.424377095 | 0.171 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.13 |  |
| 9 | infinity | 0.493 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -24.46993 | 7.772577E-01 | -2.85717E+00 | 6.360286E+00 | -6.175832E+00 | 4.295691E+00 | -4.845727E+01 | 8.20877E+01 |
| 3 | -0.6700702 | -3.738105E-01 | 4.901229E-01 | -3.404526E+00 | 7.337168E+00 | 4.321632E-01 | -1.78202E+01 | 1.46554E+01 |
| 4 | -0.8486171 | 2.451188E+00 | -3.336054E+00 | 4.472075E+00 | 1.447504E+00 | -1.027384E+01 | 8.85995E+00 | 6.508666E-02 |
| 5 | -1.605246 | 4.198877E-01 | 1.352835E-01 | -5.490369E-02 | -9.314438E-02 | -3.62637E-01 | -2.980852E-01 | 1.075243E+00 |
| 6 | -3.409242 | -6.310128E-01 | 2.702612E-01 | 1.082885E+00 | -2.564719E+00 | -1.728103E+00 | 8.389525E+00 | -6.270638E+00 |
| 7 | -0.1524673 | -4.013282E-01 | 2.63578E-01 | -1.689917E-01 | 3.55049E-02 | 1.36183E-02 | -9.859487E-03 | 1.518319E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.222 | mm | 0.00889 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.637 | mm | 0.0131 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.919 | mm | 0.0234 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.448 | mm | 0.0676 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, aspheric terms.
