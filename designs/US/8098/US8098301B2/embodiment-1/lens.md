# Zoom lens, 8 elements, 4.64 to 13.23 mm, f/2.87 to 5.58

- lens: US8098301B2/embodiment-1
- source: US8098301B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.64 to 13.23
- f_number: 2.87 to 5.58
- half_field_deg: 32.65 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 8
elements and 6 aspheric surfaces. The focal length is 4.64 to 13.23 mm at f/2.87 to 5.58, with a
half field of 32.65 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.64 | 2.87 | 32.65 | 1.35 | 8.81 | 3.8 |
| 2 | 7.83 | 3.91 | 19.35 | 3.44 | 3.55 | 6.96 |
| 3 | 13.23 | 5.58 | 11.9 | 1.35 | 0.65 | 11.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.083 | 0.55 | 1.847 / 23.8 | element 1 |
| 2 | 9.115 | 1.47 | air |  |
| 3 | infinity | 6.7 | 1.834 / 37.3 |  |
| 4 | infinity | 0.4 | air |  |
| 5 | 65.617 | 1.19 | 1.607 / 27 | element 2, asphere |
| 6 | -15.172 | d6 | air | asphere |
| 7 | -8.085 | 0.5 | 1.53 / 55.8 | element 3 |
| 8 | 8.354 | 1.17 | 1.607 / 27 | element 4 |
| 9 | 239.774 | d9 | air |  |
| 10 | 4.262 | 1.75 | 1.583 / 59.5 | element 5, asphere |
| 11 | -10.571 | 0.5 | air | asphere |
| 12 | 5.333 | 1.6 | 1.689 / 31.2 | element 6 |
| 13 | -4.708 | 0.6 | 1.847 / 23.8 | element 7 |
| 14 | 2.626 | d14 | air |  |
| 15 | -10.648 | 1.72 | 1.53 / 55.8 | element 8, asphere |
| 16 | -3.665 | 1.1 | air | asphere |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.859E-04 | -5.509E-05 | 5.996E-06 | 0 |
| 6 | 0 | -6.503E-04 | -4.962E-05 | 6.635E-06 | -3.189E-08 |
| 10 | 0 | -1.479E-03 | 5.004E-05 | -1.637E-05 | 2.944E-07 |
| 11 | 0 | 7.641E-04 | 7.094E-05 | -2.347E-05 | 1.185E-06 |
| 15 | 0 | 1.685E-03 | 0 | 0 | 0 |
| 16 | 0 | 7.058E-03 | 5.079E-05 | -2.526E-05 | 2.518E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.64 | mm | 0.0186 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.83 | mm | 0.0313 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 13.23 | mm | 0.0529 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
