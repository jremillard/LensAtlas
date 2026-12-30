# Zoom lens, 10 elements, 1 to 9.1 mm, f/1.85 to 2.9

- lens: US7199941B2/table-5
- source: US7199941B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.1
- f_number: 1.85 to 2.9
- half_field_deg: 33.21 to 3.335
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 9.1 mm at f/1.85 to 2.9, with a half field of 33.21 to 3.335
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 33.21 | 0.145 | 3.026 | 0.984 | 1.126 | 0.58792 |
| 2 | 4.09 | 2.18 | 7.9 | 2.199 | 0.973 | 0.257 | 1.853 | 0.58674 |
| 3 | 9.1 | 2.9 | 3.335 | 3.026 | 0.145 | 1.085 | 1.026 | 0.59249 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.8578 | 0.145 | 1.92286 / 20.9 | element 1 |
| 2 | 3.9941 | 0.536 | 1.75500 / 52.3 | element 2 |
| 3 | 104.0376 | 0.036 | air |  |
| 4 | 4.0910 | 0.411 | 1.88300 / 40.8 | element 3 |
| 5 | 15.0472 | d5 | air |  |
| 6 | 15.0472 | 0.073 | 1.88300 / 40.8 | element 4 |
| 7 | 1.4333 | 0.315 | air |  |
| 8 | -1.4974 | 0.073 | 1.83500 / 43.0 | element 5 |
| 9 | 1.8748 | 0.304 | 1.92286 / 20.9 | element 6 |
| 10 | -5.5186 | d10 | air |  |
| 11 | infinity | 0.364 | air | stop |
| 12 | 1.6731 | 1.273 | 1.80610 / 40.7 | element 7, asphere |
| 13 | infinity | 0.158 | 1.84666 / 23.8 | element 8 |
| 14 | 1.4057 | 0.091 | air |  |
| 15 | 1.9999 | 0.34 | 1.49700 / 81.5 | element 9 |
| 16 | -10.1546 | d16 | air |  |
| 17 | 1.7656 | 0.551 | 1.48749 / 70.4 | element 10, asphere |
| 18 | -5.3089 | d18 | air |  |
| 19 | infinity | 0.373 | 1.55671 / 58.6 | prism, filter or cover glass |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -1.082736 | 1.23738E-02 | 1.75719E-03 | 3.61262E-04 |
| 17 | 0.220865 | -4.10063E-02 | -9.91149E-03 | 3.74162E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00604 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 4.09 | mm | 0.0164 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 9.1 | mm | 0.0364 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
