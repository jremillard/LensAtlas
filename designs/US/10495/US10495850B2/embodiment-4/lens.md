# Miniature camera lens, 6 elements, 4.36 mm, f/2.65

- lens: US10495850B2/embodiment-4
- source: US10495850B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.36
- f_number: 2.65
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The
focal length is 4.36 mm at f/2.65, with a half field of 40.7 degrees.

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
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.5 | 0.6 | 1.639 / 44.9 | element 1 |
| 2 | 3.138 | 1.998 | air |  |
| 3 | 4.36 | 2.437 | 1.788 / 47.4 | element 2 |
| 4 | 196.078 | 0.107 | air |  |
| 5 | infinity | 0.134 | air | stop |
| 6 | 6.614 | 0.4 | 1.642 / 22.5 | element 3, asphere |
| 7 | 2.574 | 0.152 | air | asphere |
| 8 | 4.31 | 1.741 | 1.534 / 55.9 | element 4, asphere |
| 9 | -2.264 | 0.04 | air | asphere |
| 10 | 2.577 | 0.472 | 1.582 / 30.2 | element 5, asphere |
| 11 | 1.897 | 1.369 | air | asphere |
| 12 | 5.642 | 0.46 | 1.614 / 26 | element 6, asphere |
| 13 | 2.264 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.494 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | -47.935 | -4.8062E-02 | 2.4774E-02 | -1.4573E-02 | 0 | 0 | 0 | 0 |
| 7 | -1.4256 | -7.4393E-02 | 3.0634E-02 | -1.1959E-03 | -4.6551E-03 | 8.6768E-04 | 0 | 0 |
| 8 | -40.853 | 4.1473E-02 | -4.9128E-02 | 3.6761E-02 | -1.2082E-02 | 1.538E-03 | 0 | 0 |
| 9 | -0.6993 | -1.2021E-02 | 4.0211E-03 | -3.0148E-03 | 1.5656E-03 | -6.1363E-04 | 1.4056E-04 | 0 |
| 10 | -9.6228 | 2.1352E-02 | -3.2636E-02 | 1.4766E-02 | -4.8618E-03 | 9.167E-04 | -7.3857E-05 | 0 |
| 11 | -1.8057 | -1.6748E-02 | -4.1751E-03 | 2.4917E-03 | -6.4727E-04 | 1.1042E-04 | -1.1392E-05 | 5.0632E-07 |
| 12 | -6.3417 | -1.078E-01 | 3.6858E-02 | -9.7559E-03 | 1.9556E-03 | -2.3786E-04 | 1.5234E-05 | -3.9572E-07 |
| 13 | -7.943 | -5.6928E-02 | 1.7816E-02 | -4.3534E-03 | 7.204E-04 | -7.5227E-05 | 4.4445E-06 | -1.1047E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.36 | mm | 0.0174 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.2 | mm | 0.0816 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.83 | mm | 0.0546 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.58 | mm | 0.133 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.5 | mm | 0.052 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
