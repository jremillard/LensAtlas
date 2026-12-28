# Wide-angle lens, 4 elements, 1.65 mm, f/2.35

- lens: US8842379B2/embodiment-7
- source: US8842379B2
- example: Embodiment 7, TABLE-US-00025 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.65
- f_number: 2.35
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.65 mm at f/2.35, with a half field of
46.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.431 | 0.458 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.167 | 0.216 | air | asphere |
| 3 | infinity | 0.029 | air | stop |
| 4 | -74.237 | 0.758 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.625 | 0.202 | air | asphere |
| 6 | -0.251 | 0.23 | 1.64 / 23.3 | element 3, asphere |
| 7 | -0.615 | 0.052 | air | asphere |
| 8 | 0.608 | 0.614 | 1.544 / 55.9 | element 4, asphere |
| 9 | 54.713 | 0.5 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.533 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -10.844 | 5.684E-01 | -5.5062E-01 | 7.6816E-01 | -2.9983E-01 | -6.3313E-02 |
| 2 | 2.9343 | 1.606E-01 | -5.3901E-01 | -2.2273E+00 | -1.6346E+00 | -2.1712E+01 |
| 4 | -50 | -5.2604E-01 | 2.5457E+00 | -3.5186E+01 | -5.6533E+00 | 7.1115E+02 |
| 5 | -0.80894 | -2.2791E-01 | -3.907E-01 | -2.7095E+00 | 5.7128E+00 | 6.0354E-06 |
| 6 | -2.0226 | -1.4188E+00 | 1.9489E+00 | -7.0908E-01 | 1.2382E+01 | -1.7647E+01 |
| 7 | -0.76131 | 3.8724E-01 | -8.3592E-01 | 1.9635E+00 | -1.0249E+00 | -3.0406E-02 |
| 8 | -7.356 | 4.5043E-03 | 2.1228E-02 | -5.8452E-02 | 1.8788E-02 | -2.1417E-03 |
| 9 | 75 | 6.121E-02 | 1.4928E-02 | -6.8749E-02 | 2.7937E-02 | -3.767E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.65 | mm | 0.0066 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -30.6 | mm | 0.245 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.15 | mm | 0.0092 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.88 | mm | 0.00704 | printed | TABLE-US-00025 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.12 | mm | 0.00896 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
