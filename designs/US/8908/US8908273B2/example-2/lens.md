# Zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88

- lens: US8908273B2/example-2
- source: US8908273B2
- example: Example 2, TABLE-US-00002 in text.md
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
| 1 | 16.48 | 2.884 | 54 | 27.37 | 4.87 | 3.17 | 12.5 | 38.505148 |
| 2 | 24 | 2.884 | 42 | 11.19 | 5.37 | 6.9 | 5.81 | 48.857929 |
| 3 | 33.95 | 2.884 | 31.5 | 1.59 | 5.72 | 9.74 | 0.3 | 64.042401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.943 | 3 | 1.7669 / 46.85 | element 1, asphere |
| 2 | 14.571 | 12.74 | air | asphere |
| 3 | -116.435 | 1.55 | 1.883 / 40.76 | element 2 |
| 4 | 155.379 | 2.28 | air |  |
| 5 | -103.837 | 1.5 | 1.60972 / 53.12 | element 3 |
| 6 | 71.864 | 0.2 | 1.55389 / 38.09 | element 4 |
| 7 | 64.903 | 1 | air | asphere |
| 8 | 61.824 | 5.28 | 1.69694 / 28.43 | element 5 |
| 9 | -82.7 | d9 | air |  |
| 10 | 57.224 | 1.05 | 1.84666 / 23.78 | element 6 |
| 11 | 25.769 | 5.16 | 1.61699 / 43.08 | element 7 |
| 12 | -104.954 | d12 | air |  |
| 13 | 45.674 | 4.89 | 1.55319 / 49.96 | element 8 |
| 14 | -82.7 | d14 | air |  |
| 15 | infinity | 1.54 | air | stop |
| 16 | -137.172 | 2.14 | 1.84666 / 23.78 | element 9 |
| 17 | -44.7 | 1 | 1.87656 / 36.33 | element 10 |
| 18 | 46.002 | 4.67 | air | asphere |
| 19 | -27.961 | 0.8 | 1.883 / 40.76 | element 11 |
| 20 | -90.721 | 0.15 | air |  |
| 21 | 124.583 | 4.3 | 1.84666 / 23.78 | element 12 |
| 22 | -50.211 | d22 | air |  |
| 23 | 31.982 | 8.14 | 1.49782 / 82.51 | element 13 |
| 24 | -36.308 | 1.1 | 1.85275 / 41.53 | element 14 |
| 25 | 459.166 | 0.05 | air |  |
| 26 | 52.795 | 5.92 | 1.49782 / 82.51 | element 15 |
| 27 | -53.353 | 0.15 | air |  |
| 28 | 48.593 | 1.1 | 1.883 / 40.76 | element 16 |
| 29 | 20.995 | 11.59 | 1.49782 / 82.51 | element 17 |
| 30 | -41.053 | 1.6 | 1.883 / 40.76 | element 18 |
| 31 | -97.91 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.296E-06 | 3.898E-09 | -2.279E-12 | -3.793E-15 | 4.018E-18 |
| 2 | -0.795 | 7.276E-06 | -6.558E-09 | 9.77E-11 | 0 | 0 |
| 7 | -24.978 | 9.573E-06 | -2.997E-08 | 3.432E-11 | 0 | 0 |
| 18 | 3.325 | -3.108E-06 | -3.879E-09 | -1.171E-11 | 3.651E-14 | 0 |
| 31 | 3.972 | 1.066E-05 | 9.92E-09 | -5.022E-12 | 1.113E-13 | 4.038E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.5 | mm | 0.154 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.0 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.85 | mm | 0.195 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.01 | mm | 0.256 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
