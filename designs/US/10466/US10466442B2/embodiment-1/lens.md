# Infrared lens, 4 elements, 3.18 mm, f/2.21

- lens: US10466442B2/embodiment-1
- source: US10466442B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.18
- f_number: 2.21
- half_field_deg: 13
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection device,
detecting module and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.18 mm at f/2.21, with a half field of 13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.015 | air | stop |
| 2 | infinity | 0.122 | 1.451 / 67.8 |  |
| 3 | infinity | 0.015 | air |  |
| 4 | infinity | 0.223 | 1.508 / 64.2 |  |
| 5 | infinity | 0.08 | air |  |
| 6 | 1.1 | 0.696 | 1.594 / 26 | element 1, asphere |
| 7 | -1.245 | 0.093 | air | asphere |
| 8 | -0.558 | 0.388 | 1.634 / 20.4 | element 2, asphere |
| 9 | -39.375 | 0.225 | air | asphere |
| 10 | 0.476 | 0.25 | 1.626 / 21.5 | element 3, asphere |
| 11 | 0.445 | 1.178 | air | asphere |
| 12 | 6.343 | 0.5 | 1.617 / 23.5 | element 4, asphere |
| 13 | -1.878 | 0.12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -1.255 | 8.389E-02 | -1.1837E-01 | 1.5791E-01 | -4.3886E-01 | 1.7287E-01 |
| 7 | -9.4133 | 4.1217E-01 | -1.8862E+00 | 6.2597E+00 | -8.3209E+00 | 3.6144E+00 |
| 8 | -5.2864 | 7.5428E-01 | -1.7874E+00 | 5.4005E+00 | -6.0933E+00 | 2.2067E+00 |
| 9 | -69.336 | 8.661E-01 | -9.984E-01 | 4.0762E+00 | -1.149E+01 | 1.8711E+01 |
| 10 | -1.9982 | -1.9367E-01 | -9.0397E-01 | -4.1163E+00 | 1.0128E+01 | -7.6227E+00 |
| 11 | -1.2984 | -6.3328E-01 | -1.2684E+00 | -2.3361E+00 | 1.7356E+01 | -2.0594E+01 |
| 12 | -0.0668 | 4.1909E-02 | 2.1292E-01 | -1.2023E-01 | 8.3341E-02 | 5.722E-02 |
| 13 | 0.90338 | 5.8638E-03 | 4.0553E-01 | -7.4961E-01 | 1.0856E+00 | -3.7741E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.18 | mm | 0.0127 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.11 | mm | 0.00888 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -0.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.19 | mm | 0.0415 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
