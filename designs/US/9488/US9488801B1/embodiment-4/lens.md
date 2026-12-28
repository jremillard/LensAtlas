# Miniature camera lens, 4 elements, 3.507 mm, f/2.23

- lens: US9488801B1/embodiment-4
- source: US9488801B1
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.507
- f_number: 2.23
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.507 mm at
f/2.23, with a half field of 39.4 degrees.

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
- Half field: 39.4017 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.563847 | 0.766 | 1.515 / 56.55 | element 1, stop, asphere |
| 2 | -90 | 0.044 | air | asphere |
| 3 | 12.459639 | 0.29 | 1.642 / 22.46 | element 2, asphere |
| 4 | 3.673547 | 0.489 | air | asphere |
| 5 | -3.190597 | 0.997 | 1.544 / 56.09 | element 3, asphere |
| 6 | -0.784372 | 0.03 | air | asphere |
| 7 | 90 | 0.508 | 1.515 / 56.55 | element 4, asphere |
| 8 | 0.785546 | 0.286 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.13 |  |
| 10 | infinity | 0.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.1856652 | -1.016637E-02 | -8.714509E-02 | 2.635062E-01 | -6.736484E-01 | 8.317448E-01 | -5.558668E-01 | 1.073077E-01 |
| 2 | -1063.089 | -2.210979E-01 | 1.047406E-01 | -2.491387E-01 | 3.830277E-01 | -1.203248E-01 | -2.062173E-01 | 8.919934E-02 |
| 3 | -881.7809 | -1.159616E-01 | 1.32954E-01 | -1.161372E+00 | 4.83271E+00 | -1.084333E+01 | 1.5157E+01 | -1.284873E+01 |
| 4 | 6.226942 | 3.164265E-02 | -2.254061E-02 | 6.987919E-02 | -2.924418E-02 | 3.157249E-02 | 1.126484E-02 | -6.62892E-03 |
| 5 | 8.29987 | 1.764761E-02 | 9.37259E-02 | -1.025491E+00 | 3.457054E+00 | -6.799722E+00 | 8.510945E+00 | -6.472109E+00 |
| 6 | -6.012735 | -5.054495E-01 | 1.386596E+00 | -3.19657E+00 | 5.005168E+00 | -5.185228E+00 | 3.492638E+00 | -1.451828E+00 |
| 7 | -60.81157 | -1.415905E-01 | -4.120596E-02 | 1.001778E-01 | -4.767279E-02 | 1.062763E-02 | -1.169314E-03 | 5.045912E-05 |
| 8 | -5.8866 | -1.06951E-01 | 4.814001E-02 | -1.667447E-02 | 4.031905E-03 | -6.770646E-04 | 7.190984E-05 | -3.601511E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 5.909368E+00 | -1.119378E+00 |
| 4 | 0 | 0 |
| 5 | 2.681047E+00 | -4.619522E-01 |
| 6 | 3.354745E-01 | -3.28494E-02 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5072 | mm | 0.014 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.986 | mm | 0.0239 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.15 | mm | 0.0652 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.662 | mm | 0.0133 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.538 | mm | 0.0123 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.4017 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -8.22056): printed -8.15 is at the 555 nm reference
  wavelength while the listed indices are d-line (V=22.46), which gives -8.221.
