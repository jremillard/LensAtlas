# Infrared lens, 6 elements, 2.24 mm, f/1.7

- lens: US10895716B2/embodiment-4
- source: US10895716B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.24
- f_number: 1.7
- half_field_deg: 45.1
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 6
elements and 12 aspheric surfaces. The focal length is 2.24 mm at f/1.7, with a half field of 45.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air |  |
| 2 | -1.242 | 0.304 | 1.641 / 19.4 | element 1, asphere |
| 3 | -2.025 | 0.322 | air | asphere |
| 4 | infinity | -0.052 | air | stop |
| 5 | 1.905 | 0.751 | 1.535 / 56 | element 2, asphere |
| 6 | -2.597 | 0.03 | air | asphere |
| 7 | infinity | 0.069 | air |  |
| 8 | -7.386 | 0.23 | 1.641 / 19.4 | element 3, asphere |
| 9 | -19.299 | 0.124 | air | asphere |
| 10 | 3.573 | 0.39 | 1.641 / 19.4 | element 4, asphere |
| 11 | 7.225 | 0.225 | air | asphere |
| 12 | -8.506 | 0.3 | 1.641 / 19.4 | element 5, asphere |
| 13 | -1.156 | 0.275 | air | asphere |
| 14 | -3.029 | 0.23 | 1.641 / 19.4 | element 6, asphere |
| 15 | 1.36 | 0.326 | air | asphere |
| 16 | infinity | 0.3 | 1.508 / 64.2 |  |
| 17 | infinity | 0.366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 6.9657E-01 | -6.6311E-01 | 6.0409E-01 | -3.1859E-01 | 8.4231E-02 | 0 | 0 |
| 3 | 0 | 7.6575E-01 | -7.9021E-01 | 1.175E+00 | -1.2754E+00 | 8.2937E-01 | 0 | 0 |
| 5 | 0 | 1.0894E-01 | -4.1029E-01 | 8.0629E-02 | 4.4357E-01 | -6.6268E-01 | 0 | 0 |
| 6 | 0 | -2.1213E-01 | 6.9351E-02 | -1.5969E-01 | 2.3814E-01 | -2.2E-01 | 0 | 0 |
| 8 | 0 | -5.3546E-04 | 1.0137E-01 | -5.5757E-01 | 1.1155E+00 | -6.8658E-01 | 0 | 0 |
| 9 | 0 | -4.3717E-02 | 4.3364E-01 | -1.6497E+00 | 2.4997E+00 | -1.3236E+00 | 0 | 0 |
| 10 | 0 | -3.2014E-01 | 5.1927E-01 | -1.293E+00 | 1.0156E+00 | 3.5113E-01 | -5.8375E-01 | 0 |
| 11 | 0 | -3.1953E-01 | -5.2277E-02 | 4.7187E-01 | -2.5558E+00 | 5.1018E+00 | -4.3433E+00 | 1.3578E+00 |
| 12 | 34.678 | -5.7952E-02 | -3.5674E-01 | 1.3212E+00 | -2.8371E+00 | 3.2572E+00 | -1.6368E+00 | 0 |
| 13 | 0 | 4.9938E-01 | -7.4864E-01 | 1.9092E+00 | -1.8817E+00 | 8.0294E-01 | -1.0513E-01 | 0 |
| 14 | 0 | -2.5853E-01 | -1.9369E-01 | 1.1784E+00 | -1.8529E+00 | 1.3329E+00 | -3.4873E-01 | 0 |
| 15 | -0.32705 | -7.6238E-01 | 1.0094E+00 | -1.1523E+00 | 9.0593E-01 | -4.6369E-01 | 1.3675E-01 | -1.7725E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.24 | mm | 0.00896 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.8 | mm | 0.15 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.58 | mm | 0.0846 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.05 | mm | 0.0164 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.43 | mm | 0.0114 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
