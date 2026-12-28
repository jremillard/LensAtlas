# Wide-angle lens, 4 elements, 0.95 mm, f/2.04

- lens: US11237362B2/embodiment-7
- source: US11237362B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.95
- f_number: 2.04
- half_field_deg: 51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 0.95 mm at f/2.04, with a half field of 51
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.395 | 0.253 | 1.545 / 56.1 | element 1, asphere |
| 2 | 2.955 | 0.168 | air | asphere |
| 3 | infinity | 0.112 | air | stop |
| 4 | -3.351 | 0.809 | 1.544 / 56 | element 2, asphere |
| 5 | -1.057 | -0.203 | air | asphere |
| 6 | infinity | 0.233 | air |  |
| 7 | 1.224 | 0.99 | 1.544 / 56 | element 3, asphere |
| 8 | -0.408 | 0.075 | air | asphere |
| 9 | -0.291 | 0.441 | 1.669 / 19.4 | element 4, asphere |
| 10 | -0.648 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.329 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -73.258 | 8.8403E-01 | 4.7153E+00 | -4.9595E+01 | 2.2657E+02 | -5.517E+02 | 6.9765E+02 | -3.6117E+02 |
| 2 | 0 | 4.4739E+00 | 1.7968E+01 | -5.7581E+02 | 8.0448E+03 | -6.2731E+04 | 3.8961E+05 | -1.1506E+06 |
| 4 | 0 | 9.1663E-01 | 2.6656E+00 | -1.3068E+01 | -2.1192E+01 | 0 | 0 | 0 |
| 5 | 0 | -1.1295E+00 | 1.026E+01 | -5.1203E+01 | 1.4509E+02 | -2.1583E+02 | 1.2868E+02 | 0 |
| 7 | -20.176 | 1.6627E-01 | 3.6505E+00 | -2.6797E+01 | 9.8058E+01 | -2.1525E+02 | 2.784E+02 | -1.913E+02 |
| 8 | -4.6797 | -2.0211E+00 | 1.604E+01 | -7.3484E+01 | 1.8966E+02 | -2.7274E+02 | 1.9694E+02 | -4.3262E+01 |
| 9 | -2.3712 | -1.9775E-01 | 6.6611E+00 | -3.4205E+01 | 6.3784E+01 | 3.1014E+01 | -3.2797E+02 | 5.5774E+02 |
| 10 | -0.92305 | 1.1977E+00 | 8.851E-02 | -3.0662E+00 | 5.9913E+00 | -8.8102E+00 | 2.4985E+01 | -5.2214E+01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 5.2157E+01 | 0 |
| 8 | -1.1814E+01 | 0 |
| 9 | -4.1361E+02 | 1.1716E+02 |
| 10 | 4.9957E+01 | -1.7442E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.72 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.56 | mm | 0.0125 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
