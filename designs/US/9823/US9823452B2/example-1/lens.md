# Zoom lens, 9 elements, 14.22 to 40.98 mm, f/3.5 to 5.71

- lens: US9823452B2/example-1
- source: US9823452B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.22 to 40.98
- f_number: 3.5 to 5.71
- half_field_deg: 40.99 to 15.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 6 aspheric surfaces. The focal length is 14.22 to 40.98 mm at f/3.5 to
5.71, with a half field of 40.99 to 15.24 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.22 | 3.5 | 40.995 | 6.98 | 9.12 | 12.54 | 1 |
| 2 | 23.81 | 4.6 | 25.655 | 9 | 3.17 | 9.53 | 12.27 |
| 3 | 40.98 | 5.71 | 15.24 | 4.85 | 1 | 5.31 | 30.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.1 | 1.8 | 1.83481 / 42.71 | element 1 |
| 2 | 11.956 | 4.92 | air |  |
| 3 | 59.823 | 1.5 | 1.59201 / 67.02 | element 2, asphere |
| 4 | 28.155 | 1.02 | air | asphere |
| 5 | 19.626 | 2.3 | 1.92286 / 20.88 | element 3 |
| 6 | 32.237 | d6 | air |  |
| 7 | -17.018 | 1.2 | 1.7725 / 49.6 | element 4 |
| 8 | -39.471 | d8 | air |  |
| 9 | 13.205 | 2.8 | 1.72903 / 54.04 | element 5, asphere |
| 10 | -31.856 | 1.3 | air | asphere |
| 11 | infinity | 3.06 | air | stop |
| 12 | 370.897 | 1 | 1.90366 / 31.32 | element 6 |
| 13 | 8.966 | 3.28 | 1.497 / 81.54 | element 7 |
| 14 | -18.854 | d14 | air |  |
| 15 | -301.296 | 3.1 | 1.84666 / 23.78 | element 8 |
| 16 | -26.181 | 2.21 | air |  |
| 17 | -14.296 | 1.5 | 1.53071 / 55.69 | element 9, asphere |
| 18 | 67.009 | d18 | air | asphere |
| 19 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -9.88881E-06 | 5.72619E-08 | 1.12416E-09 |
| 4 | 0 | -4.0123E-05 | 0 | 0 |
| 9 | 0 | -6.44677E-05 | 1.38804E-07 | 0 |
| 10 | 0.225 | 5.60522E-05 | 9.01E-08 | 0 |
| 17 | 0 | -2.08357E-05 | 0 | 0 |
| 18 | 0 | -5.30001E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.22 | mm | 0.0569 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.995 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 23.81 | mm | 0.0952 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 40.98 | mm | 0.164 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
