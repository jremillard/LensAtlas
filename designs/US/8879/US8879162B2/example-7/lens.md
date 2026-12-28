# Zoom lens, 6 elements, 4.86 to 18.61 mm, f/2.96 to 6.65

- lens: US8879162B2/example-7
- source: US8879162B2
- example: Example 7, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.86 to 18.61
- f_number: 2.96 to 6.65
- half_field_deg: 43.03 to 11.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 4.86 to 18.61 mm at
f/2.96 to 6.65, with a half field of 43.03 to 11.53 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.86 | 2.96 | 43.03 | 10.84 | 2.37 | 3.84 |
| 2 | 9.27 | 4.16 | 22.555 | 4.43 | 7.67 | 3.47 |
| 3 | 18.61 | 6.65 | 11.53 | 0.72 | 17.8 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.43 | 0.91 | 1.497 / 81.54 | element 1, asphere |
| 2 | 5.58 | 1.6 | air | asphere |
| 3 | 9.604 | 1.32 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14 | d4 | air | asphere |
| 5 | infinity | 0.74 | air | stop |
| 6 | 4.213 | 1.34 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -12.201 | 0.1 | air | asphere |
| 8 | 7.099 | 1.21 | 1.58313 / 59.38 | element 4 |
| 9 | -16.655 | 0.4 | 1.64769 / 33.79 | element 5 |
| 10 | 2.973 | d10 | air |  |
| 11 | -54.836 | 1.54 | 1.53071 / 55.69 | element 6 |
| 12 | -8.059 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.88172E-03 | -8.26946E-05 | 1.6683E-06 | -1.3965E-08 |
| 2 | 0.02 | 2.22905E-03 | 4.46761E-05 | -4.28166E-06 | 0 |
| 3 | 0 | -3.40638E-04 | 0 | 0 | 0 |
| 4 | 0 | -9.95014E-04 | -2.7605E-05 | 1.4764E-06 | -2.0923E-08 |
| 6 | 0.37 | -2.53287E-03 | 3.51677E-05 | -3.96905E-05 | 0 |
| 7 | 0 | 4.12045E-04 | 1.0095E-04 | -3.59184E-05 | 0 |
| 12 | 0 | 6.34942E-04 | -1.39741E-05 | 4.07374E-07 | -4.92068E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.86 | mm | 0.0194 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 9.27 | mm | 0.0371 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 18.61 | mm | 0.0744 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
