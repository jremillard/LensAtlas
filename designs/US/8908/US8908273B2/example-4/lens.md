# Zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88

- lens: US8908273B2/example-4
- source: US8908273B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 2.88
- half_field_deg: 54 to 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped therewith
and method for manufacturing imaging lens". It has 18 elements and 5 aspheric surfaces. The focal
length is 16.48 to 33.95 mm at f/2.88, with a half field of 54 to 31.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d12 | d14 | d22 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.884 | 54 | 27.36 | 5.02 | 3.17 | 12.5 | 38.536359 |
| 2 | 24 | 2.884 | 42 | 11.18 | 5.4 | 6.73 | 5.72 | 49.042187 |
| 3 | 33.95 | 2.884 | 31.5 | 1.63 | 5.73 | 9.47 | 0.15 | 64.260556 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.854 | 3 | 1.7669 / 46.85 | element 1, asphere |
| 2 | 14.895 | 12.52 | air | asphere |
| 3 | -119.197 | 1.55 | 1.883 / 40.76 | element 2 |
| 4 | 153.8 | 2.37 | air |  |
| 5 | -99.957 | 1.5 | 1.58117 / 55.8 | element 3 |
| 6 | 70.459 | 0.2 | 1.55389 / 38.09 | element 4 |
| 7 | 70.337 | 1 | air | asphere |
| 8 | 58.073 | 5.12 | 1.6987 / 28.35 | element 5 |
| 9 | -102.834 | d9 | air |  |
| 10 | 60.699 | 1.05 | 1.84666 / 23.78 | element 6 |
| 11 | 26.752 | 5.02 | 1.61593 / 42 | element 7 |
| 12 | -96.705 | d12 | air |  |
| 13 | 44.671 | 4.86 | 1.5542 / 52.03 | element 8 |
| 14 | -85.562 | d14 | air |  |
| 15 | infinity | 1.69 | air | stop |
| 16 | -107.454 | 2.32 | 1.834 / 24.05 | element 9 |
| 17 | -45.271 | 1 | 1.87834 / 37.97 | element 10 |
| 18 | 48.988 | 4.58 | air |  |
| 19 | -27.883 | 0.8 | 1.88105 / 40.81 | element 11 |
| 20 | -84.274 | 0.15 | air |  |
| 21 | 137.079 | 4.27 | 1.84666 / 23.78 | element 12 |
| 22 | -48.636 | d22 | air | asphere |
| 23 | 32.159 | 8.01 | 1.49782 / 82.51 | element 13 |
| 24 | -36.284 | 1.1 | 1.85199 / 41.55 | element 14 |
| 25 | 486.061 | 0.05 | air |  |
| 26 | 51.543 | 6.05 | 1.49782 / 82.51 | element 15 |
| 27 | -53.717 | 0.15 | air |  |
| 28 | 50.562 | 1.1 | 1.883 / 40.76 | element 16 |
| 29 | 21.393 | 11.71 | 1.49782 / 82.51 | element 17 |
| 30 | -39.794 | 1.6 | 1.883 / 40.76 | element 18 |
| 31 | -91.946 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.651E-06 | 3.597E-09 | -1.035E-12 | -4.251E-15 | 3.834E-18 |
| 2 | -0.82 | 5.946E-06 | -6.965E-09 | 8.384E-11 | 0 | 0 |
| 7 | -29.387 | 1.15E-05 | -2.848E-08 | 3.562E-11 | 0 | 0 |
| 22 | -0.284 | 3.171E-07 | 4.652E-10 | -1.605E-12 | 1.111E-14 | 0 |
| 31 | 3.852 | 1.066E-05 | 9.341E-09 | -1.234E-13 | 9.226E-14 | 4.038E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.53 | mm | 0.154 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.0 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.04 | mm | 0.196 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.26 | mm | 0.257 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
