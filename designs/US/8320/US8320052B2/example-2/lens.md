# Zoom lens, 12 elements, 14.27 to 41.05 mm, f/3.57 to 6.32

- lens: US8320052B2/example-2
- source: US8320052B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.27 to 41.05
- f_number: 3.57 to 6.32
- half_field_deg: 40.9 to 15.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and image pick up
apparatus using the same". It has 12 elements and 5 aspheric surfaces. The focal length is 14.27 to
41.05 mm at f/3.57 to 6.32, with a half field of 40.9 to 15.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | 14.27 | 3.57 | 40.895 | 29.73 | 2.43 | 4.25 |
| 2 | 24.11 | 4.66 | 25.725 | 15 | 2.08 | 19.32 |
| 3 | 41.05 | 6.32 | 15.28 | 1.01 | 14.75 | 20.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.544 | 2.22 | 1.7725 / 49.6 | element 1 |
| 2 | 20.999 | 3.26 | air |  |
| 3 | 87.781 | 1.64 | 1.58313 / 59.38 | element 2 |
| 4 | 14.775 | 8.06 | air | asphere |
| 5 | 27.761 | 2.25 | 1.84666 / 23.78 | element 3 |
| 6 | 54.71 | d6 | air |  |
| 7 | 55.298 | 3.01 | 1.883 / 40.76 | element 4 |
| 8 | -72.263 | 2.61 | air |  |
| 9 | infinity | 1.88 | air | stop |
| 10 | 13.045 | 4.18 | 1.497 / 81.54 | element 5, asphere |
| 11 | -36.446 | 0.99 | 1.91082 / 35.25 | element 6 |
| 12 | 25.454 | 3.75 | air |  |
| 13 | 73.133 | 1.41 | 1.5927 / 35.31 | element 7 |
| 14 | 16.254 | 0.4 | air |  |
| 15 | 11.468 | 3.69 | 1.51742 / 52.43 | element 8 |
| 16 | 16.935 | 0.48 | air |  |
| 17 | 16.209 | 5.19 | 1.497 / 81.61 | element 9, asphere |
| 18 | -98.578 | d18 | air | asphere |
| 19 | 721.35 | 1 | 1.834 / 37.16 | element 10 |
| 20 | 23.547 | 0.8 | 1.63387 / 23.38 | element 11 |
| 21 | 62.069 | d21 | air | asphere |
| 22 | -91.27 | 4.09 | 1.7859 / 44.2 | element 12 |
| 23 | -34.762 | 10 | air |  |
| 24 | infinity | 4.8 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.615 | 5.56263E-06 | -2.88935E-07 | 4.47855E-09 | -2.99501E-11 | 7.07912E-14 |
| 10 | -0.217 | 3.97596E-05 | 1.29567E-07 | 5.98105E-09 | -2.30087E-11 | 0 |
| 17 | -2.6 | -4.12586E-05 | -4.64278E-08 | -4.14309E-08 | 2.95789E-10 | 0 |
| 18 | 9.152 | 6.16742E-05 | 6.03528E-07 | -2.84514E-08 | 2.7866E-10 | 0 |
| 21 | 0 | 4.38655E-06 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.27 | mm | 0.0571 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.11 | mm | 0.0964 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 41.05 | mm | 0.164 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
