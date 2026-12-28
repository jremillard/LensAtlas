# Zoom lens, 5 elements, 4.88 to 18.74 mm, f/2.95 to 6.66

- lens: US8879162B2/example-3
- source: US8879162B2
- example: Example 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.88 to 18.74
- f_number: 2.95 to 6.66
- half_field_deg: 42.79 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 5 elements and 8 aspheric surfaces. The focal length is 4.88 to 18.74 mm at
f/2.95 to 6.66, with a half field of 42.79 to 11.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.88 | 2.95 | 42.79 | 11.28 | 2.41 | 4.27 |
| 2 | 9.31 | 4.22 | 22.62 | 4.91 | 8.46 | 3.24 |
| 3 | 18.74 | 6.66 | 11.55 | 0.76 | 18.16 | 3.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.212 | 0.96 | 1.5311 / 55.91 | element 1, asphere |
| 2 | 5.012 | 1.28 | air | asphere |
| 3 | 7.195 | 1.36 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 3.846 | 1.47 | 1.58313 / 59.38 | element 3, asphere |
| 7 | -13.22 | 0.1 | air | asphere |
| 8 | 9.17 | 1.32 | 1.63493 / 23.9 | element 4 |
| 9 | 2.992 | d9 | air | asphere |
| 10 | -40 | 1.6 | 1.5311 / 55.91 | element 5 |
| 11 | -7.654 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.02354E-04 | -1.54766E-05 | 1.24503E-07 | 0 |
| 2 | -0.687 | 3.9091E-04 | 3.69947E-05 | -1.06912E-06 | 0 |
| 3 | 0 | -1.17271E-03 | 0 | 0 | 0 |
| 4 | 0 | -1.1518E-03 | 2.07735E-06 | -2.39987E-07 | 5.32718E-09 |
| 6 | -0.038 | -1.63619E-03 | -5.38827E-05 | -7.46946E-06 | 0 |
| 7 | 0 | 1.33473E-03 | -1.2095E-04 | 5.48702E-06 | 0 |
| 9 | 0 | 1.84642E-04 | 2.15165E-04 | 0 | 0 |
| 11 | 0 | 6.95014E-04 | -1.58986E-05 | 4.76348E-07 | -5.00332E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.88 | mm | 0.0195 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.31 | mm | 0.0372 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 18.74 | mm | 0.075 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
