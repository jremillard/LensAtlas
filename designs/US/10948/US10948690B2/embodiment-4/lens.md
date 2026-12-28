# Miniature camera lens, 5 elements, 6.51 mm, f/2.45

- lens: US10948690B2/embodiment-4
- source: US10948690B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.51
- f_number: 2.45
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.51 mm at f/2.45, with a half field of 21.5 degrees.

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
- Half field: 21.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.565 | air | stop |
| 2 | 1.692 | 0.997 | 1.545 / 56.1 | element 1, asphere |
| 3 | -2.409 | 0.045 | air | asphere |
| 4 | -2.158 | 0.449 | 1.671 / 19.3 | element 2, asphere |
| 5 | -2.935 | 0.054 | air | asphere |
| 6 | -6.027 | 0.23 | 1.544 / 56 | element 3, asphere |
| 7 | 2.278 | 0.231 | air | asphere |
| 8 | infinity | 0.128 | air |  |
| 9 | 7.272 | 0.23 | 1.544 / 56 | element 4, asphere |
| 10 | 3.582 | 1.942 | air | asphere |
| 11 | -3.907 | 0.625 | 1.544 / 56 | element 5, asphere |
| 12 | -65.561 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.269 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.25397 | -3.1098E-03 | 8.6588E-03 | -1.2733E-02 | 7.8794E-03 | -2.6483E-03 | 0 | 0 |
| 3 | -13.782 | 1.0042E-01 | -7.0384E-02 | 1.6577E-02 | 2.1957E-02 | -1.9393E-02 | 4.2901E-03 | 0 |
| 4 | -3.2006 | 2.202E-01 | -1.8182E-01 | 7.9048E-02 | 4.3427E-02 | -6.9699E-02 | 3.1198E-02 | -5.1358E-03 |
| 5 | 2.9085 | 3.8245E-01 | -4.074E-01 | 2.8483E-01 | 1.4715E-01 | -2.481E-01 | 4.4591E-02 | 1.5636E-02 |
| 6 | 2.2071 | 3.262E-01 | -2.9986E-01 | -2.0387E-01 | 1.6049E+00 | -2.2258E+00 | 1.3674E+00 | -3.2868E-01 |
| 7 | -12.905 | -5.3824E-03 | 2.2253E-01 | -9.0474E-01 | 2.1862E+00 | -2.5588E+00 | 1.4528E+00 | -2.4476E-01 |
| 9 | 42.84 | -2.7637E-01 | 5.419E-01 | -2.1929E+00 | 5.3168E+00 | -7.314E+00 | 5.2038E+00 | -1.5176E+00 |
| 10 | 5.1362 | -1.4526E-01 | 4.6392E-01 | -1.4633E+00 | 3.1185E+00 | -3.7617E+00 | 2.3559E+00 | -5.9872E-01 |
| 11 | 1.6933 | -1.1609E-01 | 1.19E-01 | -9.9606E-02 | 6.2505E-02 | -2.6497E-02 | 7.4312E-03 | -1.3118E-03 |
| 12 | 90 | -1.6282E-01 | 8.3104E-02 | -3.308E-02 | 8.2848E-03 | -1.1574E-03 | 1.1413E-04 | -3.0959E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 1.3108E-04 | -5.6252E-06 |
| 12 | 6.9775E-06 | -5.177E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.51 | mm | 0.026 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.84 | mm | 0.127 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.01 | mm | 0.0241 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.27 | mm | 0.106 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.66 | mm | 0.0613 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
