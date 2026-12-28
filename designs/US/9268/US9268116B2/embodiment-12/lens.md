# Miniature camera lens, 6 elements, 3.78 mm, f/2.37

- lens: US9268116B2/embodiment-12
- source: US9268116B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: 2.37
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.78 mm at f/2.37, with a
half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.424 | 0.487 | 1.544 / 55.9 | element 1, asphere |
| 3 | 72.464 | 0.078 | air | asphere |
| 4 | -5.202 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 17.3 | 0.275 | air | asphere |
| 6 | 6.502 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 7 | 4.667 | 0.173 | air | asphere |
| 8 | -3.877 | 0.432 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.996 | 0.05 | air | asphere |
| 10 | -5.426 | 0.649 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.323 | 0.439 | air | asphere |
| 12 | -4.075 | 0.428 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.622 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.362 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.186 | 1.4309E-01 | -6.8092E-02 | 2.3343E-01 | -6.7075E-01 | 9.1897E-01 | -5.511E-01 |
| 3 | -1 | -5.8722E-02 | 1.3043E-01 | -8.3615E-02 | -3.8003E-01 | 6.4186E-01 | -3.1146E-01 |
| 4 | -19.752 | -2.5769E-02 | 1.6764E-01 | 2.0911E-01 | -1.3141E+00 | 1.8762E+00 | -7.8596E-01 |
| 5 | -1 | -4.2022E-02 | 1.7624E-01 | -1.5191E-01 | -8.21E-02 | 1.8617E-01 | -5.5168E-02 |
| 6 | 3 | -4.0858E-01 | 6.2202E-02 | -3.7457E-01 | 6.8794E-01 | -3.7468E-01 | 3.9927E-04 |
| 7 | -0.11641 | -2.562E-01 | -2.0156E-02 | 8.3559E-02 | 8.3844E-02 | -1.8729E-02 | 1.7876E-03 |
| 8 | 2.6583 | -5.0007E-03 | 1.7894E-02 | 1.2192E-02 | -2.6533E-03 | 3.3289E-03 | -8.3227E-04 |
| 9 | -11.811 | -3.1496E-02 | -2.8039E-02 | -6.5335E-03 | 2.7377E-03 | 3.5295E-03 | 2.8157E-04 |
| 10 | 0 | 1.2262E-01 | -1.2759E-02 | -1.3257E-01 | 1.3392E-01 | -6.3948E-02 | 1.2151E-02 |
| 11 | -5.6834 | -2.5942E-02 | 1.6272E-01 | -1.1059E-01 | 3.2585E-02 | -4.549E-03 | 2.2973E-04 |
| 12 | 0.98447 | -3.6539E-02 | -2.1476E-02 | 2.5661E-02 | -7.4758E-03 | 9.2543E-04 | -5.657E-05 |
| 13 | -8.7092 | -7.1337E-02 | 2.4236E-02 | -7.0965E-03 | 1.3491E-03 | -1.6795E-04 | 9.5421E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.22 | mm | 0.0498 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -27.29 | mm | 0.218 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.66 | mm | 0.165 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00033 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.11 | mm | 0.0169 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
