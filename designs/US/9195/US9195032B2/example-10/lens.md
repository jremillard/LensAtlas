# Zoom lens, 9 elements, 4.58 to 17.67 mm, f/2.06 to 4.92

- lens: US9195032B2/example-10
- source: US9195032B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.58 to 17.67
- f_number: 2.06 to 4.92
- half_field_deg: 42.47 to 12.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus equipped with zoom lens
with bent optical path". It has 9 elements and 8 aspheric surfaces. The focal length is 4.58 to
17.67 mm at f/2.06 to 4.92, with a half field of 42.47 to 12.65 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.58 | 2.06 | 42.465 | 18.72 | 3.82 | 2.99 | 1.79 |
| 2 | 8.9 | 3.26 | 24.665 | 10.71 | 2.61 | 12.94 | 1.06 |
| 3 | 17.67 | 4.92 | 12.655 | 1.66 | 4.6 | 20.29 | 0.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.431 | 0.7 | 1.74156 / 49.21 | element 1, asphere |
| 2 | 7.498 | 2.52 | air | asphere |
| 3 | infinity | 9.6 | 1.834 / 37.18 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 23.587 | 1.4 | 1.94595 / 17.94 | element 2 |
| 6 | 48.81 | d6 | air |  |
| 7 | infinity | 0.44 | air | stop |
| 8 | 7.803 | 2.7 | 1.58253 / 59.32 | element 3, asphere |
| 9 | -99.626 | 0.2 | air | asphere |
| 10 | 8.542 | 1.38 | 1.51633 / 64.14 | element 4 |
| 11 | 10.2 | 0.5 | 1.84666 / 23.78 | element 5 |
| 12 | 5.59 | 0.88 | air |  |
| 13 | 12.617 | 0.5 | 1.64769 / 33.79 | element 6 |
| 14 | 6.926 | 1.9 | 1.58313 / 59.38 | element 7 |
| 15 | -33.63 | d15 | air |  |
| 16 | 34.163 | 0.6 | 1.58253 / 59.32 | element 8, asphere |
| 17 | 7.376 | d17 | air | asphere |
| 18 | 27.5 | 2.32 | 1.53071 / 55.69 | element 9, asphere |
| 19 | -7.809 | d19 | air | asphere |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.02335E-05 | -1.22144E-06 | 1.56276E-08 | -1.18185E-10 |
| 2 | -0.381 | -1.7464E-04 | -1.56968E-06 | 1.98476E-08 | -6.03739E-10 |
| 8 | -0.31 | -6.99639E-05 | 1.62806E-07 | 1.23244E-08 | 0 |
| 9 | 0 | 1.31566E-04 | -1.80279E-08 | 1.3E-08 | 0 |
| 16 | 0 | 2.46234E-04 | -6.33452E-06 | 3.86311E-07 | 0 |
| 17 | 0 | 2.31935E-04 | -4.77549E-06 | -2.39171E-07 | 2.15321E-09 |
| 18 | 0 | -6.23737E-04 | 2.24258E-05 | -1.07557E-06 | 0 |
| 19 | 0 | 6.10677E-04 | 2.86846E-05 | -2.10458E-06 | 2.60906E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.58 | mm | 0.0183 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.27 | mm | 0.0131 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.465 deg, position 1 | 3.61 | mm | 0.0722 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 8.9 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.49 | mm | 0.00996 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.665 deg, position 2 | 4.16 | mm | 0.0832 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 17.67 | mm | 0.0707 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.22 | mm | 0.00888 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.655 deg, position 3 | 4.16 | mm | 0.0832 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_2` (calculated 2.50582): printed BF does not follow exactly from the
  2-decimal table spaces (paraxial focus differs by 0.01-0.05).
