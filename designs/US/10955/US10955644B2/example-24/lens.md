# Zoom lens, 22 elements, 152.91 to 391.85 mm, f/4.59

- lens: US10955644B2/example-24
- source: US10955644B2
- example: Example 24, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 152.91 to 391.85
- f_number: 4.59
- half_field_deg: 4.08 to 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 22 elements and 2 aspheric surfaces. The
focal length is 152.91 to 391.85 mm at f/4.59, with a half field of 4.08 to 1.59 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 152.91 | 4.59 | 4.085 | 36.83 | 70.96 | 9.12 | 18.94 |
| 2 | 239.86 | 4.59 | 2.6 | 71.65 | 36.14 | 10.21 | 17.85 |
| 3 | 391.85 | 4.59 | 1.59 | 106.29 | 1.5 | 5.5 | 22.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.065 | 9.85 | 1.48749 / 70.23 | element 1 |
| 2 | -778.121 | 0.5 | air |  |
| 3 | 138.752 | 3.02 | 1.72047 / 34.71 | element 2 |
| 4 | 86.349 | 11 | 1.43875 / 94.66 | element 3 |
| 5 | 451.416 | d5 | air |  |
| 6 | 1708.735 | 2.1 | 1.48749 / 70.23 | element 4 |
| 7 | 41.306 | 3.9 | 1.76182 / 26.52 | element 5 |
| 8 | 70.524 | 4.24 | air |  |
| 9 | -152.174 | 1.8 | 1.72916 / 54.68 | element 6 |
| 10 | 145.23 | d10 | air |  |
| 11 | 57.513 | 5.88 | 1.762 / 40.1 | element 7 |
| 12 | 672.799 | 0.5 | air |  |
| 13 | 41.225 | 9.09 | 1.497 / 81.54 | element 8 |
| 14 | -206.918 | 1.85 | 1.6968 / 55.53 | element 9 |
| 15 | 39.441 | 11.47 | air |  |
| 16 | 66.153 | 1.8 | 1.85478 / 24.8 | element 10 |
| 17 | 33.576 | 5.82 | 1.43875 / 94.66 | element 11 |
| 18 | 272.014 | 4.49 | air |  |
| 19 | infinity | 5.63 | air | stop |
| 20 | 34.063 | 9.6 | 1.497 / 81.54 | element 12, asphere |
| 21 | -152.652 | d21 | air | asphere |
| 22 | 262.523 | 1 | 1.788 / 47.37 | element 13 |
| 23 | 31.024 | 2 | 1.85478 / 24.8 | element 14 |
| 24 | 33.34 | d24 | air |  |
| 25 | 113.031 | 1 | 1.90366 / 31.32 | element 15 |
| 26 | 42.201 | 4 | 1.48749 / 70.23 | element 16 |
| 27 | -62.511 | 3 | air |  |
| 28 | 164.301 | 2.7 | 1.85478 / 24.8 | element 17 |
| 29 | -74.587 | 0.9 | 1.43875 / 94.66 | element 18 |
| 30 | 27.258 | 2.16 | air |  |
| 31 | -52.68 | 0.9 | 1.7725 / 49.6 | element 19 |
| 32 | 56.754 | 3 | air |  |
| 33 | 45.177 | 3.3 | 1.6727 / 32.1 | element 20 |
| 34 | -145.682 | 30 | air |  |
| 35 | 37.806 | 6 | 1.738 / 32.33 | element 21 |
| 36 | -43.946 | 1.5 | 1.8081 / 22.76 | element 22 |
| 37 | 80.933 | 28.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | -2.24329E-06 | -4.35396E-10 | -1.10031E-12 |
| 21 | 0 | 1.30113E-06 | 8.50844E-10 | -1.9225E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 152.91 | mm | 0.612 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 239.86 | mm | 0.959 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 391.85 | mm | 1.57 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
