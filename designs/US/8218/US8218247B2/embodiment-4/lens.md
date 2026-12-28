# Zoom lens, 6 elements, 4.08 to 17.5 mm, f/2.83 to 5.95

- lens: US8218247B2/embodiment-4
- source: US8218247B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.08 to 17.5
- f_number: 2.83 to 5.95
- half_field_deg: 45.08 to 13.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 6
elements and 7 aspheric surfaces. The focal length is 4.08 to 17.5 mm at f/2.83 to 5.95, with a half
field of 45.08 to 13.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.08 | 2.83 | 45.08 | 15.2 | 3.038 | 2.255 |
| 2 | 8.46 | 4.07 | 25.79 | 4.734 | 7.144 | 2.563 |
| 3 | 17.5 | 5.95 | 13.16 | 0.3 | 16.91 | 1.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.948 | 1.015 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.025 | 2.078 | air | asphere |
| 3 | 9.0285 | 1.467 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 14.4948 | d4 | air |  |
| 5 | 4.011 | 1.27 | 1.58313 / 59.46 | element 3, asphere |
| 6 | 36.995 | 0.15 | air | asphere |
| 7 | 7.837 | 0.98 | 1.883 / 40.81 | element 4 |
| 8 | -4.8 | 0.4 | 1.68893 / 31.16 | element 5 |
| 9 | 3.171 | 0.6 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 29.633 | 1.479 | 1.55332 / 71.68 | element 6, asphere |
| 12 | -12.459 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.56883 / 56.04 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.7397E-04 | 4.4618E-06 | -3.7692E-08 | 1.489E-10 |
| 2 | -0.86542 | 9.196E-05 | -8.6551E-07 | -7.3756E-08 | 7.9203E-09 |
| 3 | -0.15887 | 1.4068E-04 | -5.8178E-06 | 9.1772E-08 | 1.4014E-09 |
| 5 | 0.97096 | -1.8229E-03 | 1.4076E-04 | -3.7792E-05 | 5.3775E-06 |
| 6 | -695.99 | 5.3952E-03 | 2.272E-04 | -1.6646E-06 | 1.5814E-05 |
| 11 | 0 | 7.6005E-04 | -6.1201E-05 | 8.3076E-07 | 5.6145E-26 |
| 12 | 0 | 1.73E-03 | -1.0262E-04 | 1.9453E-06 | -1.0767E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.08 | mm | 0.0163 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 8.46 | mm | 0.0338 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
