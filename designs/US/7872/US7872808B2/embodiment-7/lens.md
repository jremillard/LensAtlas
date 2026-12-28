# Zoom lens, 6 elements, 5 to 29.5 mm, f/2.62 to 5.8

- lens: US7872808B2/embodiment-7
- source: US7872808B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 29.5
- f_number: 2.62 to 5.8
- half_field_deg: 37.73 to 7.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 6 elements and 7 aspheric surfaces. The focal length is 5 to 29.5 mm at f/2.62 to 5.8,
with a half field of 37.73 to 7.47 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.62 | 37.73 | 1.56 | 22.1 | 8.09 | 1.620407 |
| 2 | 12.07 | 3.42 | 17.78 | 12.04 | 9.57 | 11.56 | 1.620373 |
| 3 | 29.5 | 5.8 | 7.47 | 12.71 | 1.87 | 21.75 | 1.615197 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.84 | 2.92 | 1.8352 / 53 | element 1 |
| 2 | -242.802 | 0.05 | 1.62524 / 25.2 | element 2 |
| 3 | 58.806 | d3 | air | asphere |
| 4 | 17.056 | 0.8 | 1.975 / 39.5 | element 3, asphere |
| 5 | 4.508 | 2.33 | air | asphere |
| 6 | 10.73 | 1.93 | 2.2326 / 16.9 | element 4, asphere |
| 7 | 16.666 | d7 | air | asphere |
| 8 | infinity | -1.1 | air | stop |
| 9 | 4.036 | 2.84 | 1.56907 / 71.3 | element 5, asphere |
| 10 | -21.96 | 0.1 | air |  |
| 11 | 16.48 | 0.5 | 1.82114 / 24.1 | element 6 |
| 12 | 5.888 | d12 | air | asphere |
| 13 | infinity | 1 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 20.553 | -2.2195E-06 | 6.34133E-09 | -1.08278E-09 | 2.44925E-12 |
| 4 | -17.1421 | -3.19288E-04 | 4.027E-06 | -1.65249E-08 | -5.50482E-11 |
| 5 | -0.960144 | -4.32507E-04 | 2.41405E-05 | -4.52161E-07 | 1.4133E-09 |
| 6 | -0.874539 | -1.42379E-04 | 6.94853E-06 | 1.71842E-08 | 0 |
| 7 | 1.63677 | -4.10464E-04 | 6.07671E-06 | 2.90225E-08 | 6.97009E-10 |
| 9 | -0.177231 | 8.18911E-05 | -6.95549E-06 | 1.18829E-06 | -1.59233E-07 |
| 12 | 1.34892 | 2.21595E-03 | 3.26756E-04 | -3.58921E-05 | 9.31966E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 12.07 | mm | 0.0483 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 29.5 | mm | 0.118 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
