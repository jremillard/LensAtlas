# Zoom lens, 9 elements, 6 to 16.8 mm, f/4 to 5.05

- lens: US7505210B2/embodiment-1
- source: US7505210B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 16.8
- f_number: 4 to 5.05
- half_field_deg: 30.98 to 11.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 9 elements
and 6 aspheric surfaces. The focal length is 6 to 16.8 mm at f/4 to 5.05, with a half field of 30.98
to 11.08 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 3.995 | 30.982 | 0.5 | 8.213 | 0.7 | 5.045 |
| 2 | 9 | 4.339 | 20.235 | 3.914 | 4.799 | 1.996 | 3.749 |
| 3 | 16.8 | 5.046 | 11.078 | 8.213 | 0.5 | 4.649 | 1.096 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.171 | 0.522 | 1.9229 / 20.88 | element 1 |
| 2 | 5.571 | 1.948 | air |  |
| 3 | infinity | 8 | 1.9037 / 31.31 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 49.94 | 1.712 | 1.6935 / 53.201 | element 2, asphere |
| 6 | -11.126 | d6 | air | asphere |
| 7 | -12.687 | 0.401 | 1.7725 / 49.624 | element 3 |
| 8 | 4.803 | 0.2 | air |  |
| 9 | 5.188 | 0.862 | 1.9229 / 20.88 | element 4 |
| 10 | 11.312 | d10 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 11.118 | 1.173 | 1.7725 / 49.624 | element 5, asphere |
| 13 | -8.613 | 2.338 | air | asphere |
| 14 | -5.217 | 0.4 | 1.7174 / 29.501 | element 6 |
| 15 | 8.57 | 1.857 | 1.4875 / 70.441 | element 7 |
| 16 | -4.137 | d16 | air |  |
| 17 | -6.514 | 0.4 | 1.835 / 42.984 | element 8 |
| 18 | -109.938 | d18 | air |  |
| 19 | 18.119 | 2.631 | 1.4875 / 70.441 | element 9, asphere |
| 20 | -6.664 | 9.032 | air | asphere |
| 21 | infinity | 1.1 | 1.5168 / 64.198 |  |
| 22 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.91E-05 | -7.93E-07 | -5.78E-08 | 1.13E-09 |
| 6 | 0 | -4.26E-05 | -2.11E-06 | -7.83E-08 | 1.15E-09 |
| 12 | 0 | -2.15E-04 | 6.96E-05 | -1.76E-05 | 3.2E-06 |
| 13 | 0 | 3.67E-04 | 8.94E-05 | -2.15E-05 | 3.78E-06 |
| 19 | 0 | -4.56E-04 | 1.2E-05 | -4.55E-07 | 6.49E-10 |
| 20 | 0 | 3.75E-04 | 2.84E-06 | 2.73E-07 | -1.22E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 16.8 | mm | 0.0672 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
