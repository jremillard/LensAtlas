# Miniature camera lens, 6 elements, 4.12 mm, f/1.43

- lens: US9507126B2/embodiment-3
- source: US9507126B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.12
- f_number: 1.43
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.12 mm at f/1.43, with a half field of 34.8 degrees.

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
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.191 | air | stop |
| 2 | 2.682 | 0.642 | 1.544 / 55.9 | element 1, asphere |
| 3 | 13.145 | 0.03 | air | asphere |
| 4 | 2.479 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.668 | 0.387 | air | asphere |
| 6 | 3.903 | 0.76 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.959 | 0.586 | air | asphere |
| 8 | -1.138 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.678 | 0.03 | air | asphere |
| 10 | 1.982 | 0.555 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.049 | 0.418 | air | asphere |
| 12 | 2.536 | 0.607 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.593 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.57256 | 7.905E-04 | -2.5117E-02 | 2.2228E-02 | -2.0287E-02 | 6.6982E-03 | -9.0366E-04 | 0 |
| 3 | -68.551 | 2.2402E-02 | -1.1486E-01 | 8.6564E-02 | -3.6662E-02 | 8.5785E-03 | -9.7086E-04 | 0 |
| 4 | -30.998 | 1.1899E-01 | -3.492E-01 | 3.41E-01 | -1.7528E-01 | 5.1405E-02 | -6.8829E-03 | 0 |
| 5 | -12.308 | 1.4854E-01 | -3.3582E-01 | 3.4738E-01 | -2.0219E-01 | 6.5817E-02 | -9.0148E-03 | 0 |
| 6 | -85.234 | 1.1557E-01 | -2.1149E-01 | 2.0018E-01 | -1.3509E-01 | 4.8501E-02 | -6.5029E-03 | 0 |
| 7 | -64.582 | -1.0701E-01 | 9.1859E-02 | -1.2241E-01 | 9.6575E-02 | -4.656E-02 | 1.2717E-02 | -1.5139E-03 |
| 8 | -1.1157 | 1.6599E-01 | -2.1342E-01 | 1.9667E-01 | -9.0947E-02 | 2.0693E-02 | -1.8289E-03 | 0 |
| 9 | -8.3533 | -1.1481E-01 | 4.4825E-02 | 8.2097E-03 | -1.6638E-03 | -3.0383E-03 | 8.4999E-04 | 0 |
| 10 | -2.3683 | -4.4703E-02 | -1.3182E-02 | 3.2982E-03 | 1.0917E-03 | -1.119E-03 | 1.6855E-04 | 0 |
| 11 | -37.048 | 1.3805E-01 | -1.5317E-01 | 7.7835E-02 | -2.5272E-02 | 4.504E-03 | -3.2067E-04 | 0 |
| 12 | -0.911 | -2.0531E-01 | 8.5004E-02 | -2.9409E-02 | 2.493E-03 | 1.5835E-03 | -4.1257E-04 | 2.8465E-05 |
| 13 | -0.74687 | -2.0796E-01 | 9.4618E-02 | -3.6829E-02 | 9.4127E-03 | -1.4235E-03 | 1.1434E-04 | -3.7493E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.12 | mm | 0.0165 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.06 | mm | 0.0485 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.02 | mm | 0.0722 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.14 | mm | 0.0331 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.06 | mm | 0.0565 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.8 | mm | 0.0704 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.34 | mm | 0.0827 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
