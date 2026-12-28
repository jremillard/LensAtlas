# Zoom lens, 8 elements, 5.13 to 38.99 mm, f/2.6 to 5.81

- lens: US7872808B2/embodiment-5
- source: US7872808B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 38.99
- f_number: 2.6 to 5.81
- half_field_deg: 37.03 to 5.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 8 elements and 9 aspheric surfaces. The focal length is 5.13 to 38.99 mm at f/2.6 to
5.81, with a half field of 37.03 to 5.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 2.6 | 37.03 | 0.66 | 21.52 | 7.51 | 1.41 | 1.493686 |
| 2 | 16.93 | 3.95 | 12.88 | 9.44 | 4.79 | 12.91 | 4.99 | 1.503347 |
| 3 | 38.99 | 5.81 | 5.67 | 19.16 | 0.86 | 24.75 | 4.39 | 1.551622 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.429 | 2.42 | 1.8352 / 53 | element 1 |
| 2 | -42.262 | 0.05 | 1.62524 / 25.2 | element 2 |
| 3 | -92.408 | d3 | air | asphere |
| 4 | -119.469 | 0.8 | 1.8352 / 53 | element 3, asphere |
| 5 | 6.742 | 2.52 | air | asphere |
| 6 | 12.805 | 1.79 | 2.2326 / 16.9 | element 4, asphere |
| 7 | 17.589 | d7 | air | asphere |
| 8 | infinity | -0.6 | air | stop |
| 9 | 5.695 | 1.74 | 1.56907 / 71.3 | element 5, asphere |
| 10 | -24.451 | 0.1 | air | asphere |
| 11 | 5.205 | 1.03 | 1.497 / 81.5 | element 6 |
| 12 | 6.718 | 0.5 | 1.84666 / 23.8 | element 7 |
| 13 | 3.686 | d13 | air |  |
| 14 | 16.461 | 1.6 | 1.864 / 40.6 | element 8, asphere |
| 15 | 68.918 | d15 | air | asphere |
| 16 | infinity | 1 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 4.0257 | 2.57307E-06 | -5.48547E-08 | 1.70269E-09 | -1.39215E-11 |
| 4 | 0 | 1.80934E-04 | -2.98911E-06 | 6.71609E-09 | 6.06367E-12 |
| 5 | 0.0492328 | -1.35892E-04 | 4.76631E-06 | 9.24951E-08 | -1.29227E-08 |
| 6 | 0 | -4.97175E-04 | 4.57313E-06 | -7.32617E-09 | -1.20111E-09 |
| 7 | 0 | -5.46487E-04 | 1.89096E-06 | 8.82915E-08 | -2.32868E-09 |
| 9 | -0.00786031 | -5.15543E-04 | -1.49767E-05 | 3.07034E-07 | 0 |
| 10 | -9.28821 | 1.43436E-04 | -5.85147E-06 | 5.3954E-07 | 0 |
| 14 | -12.2705 | -5.55275E-04 | -3.57614E-05 | 1.26339E-06 | -5.48372E-08 |
| 15 | 0 | -1.1493E-03 | -8.90277E-06 | 3.21463E-08 | -1.26907E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 16.93 | mm | 0.0677 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 38.99 | mm | 0.156 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
