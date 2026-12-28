# Zoom lens, 13 elements, 5.15 to 35.18 mm, f/3.07 to 5.74

- lens: US8928989B2/example-4
- source: US8928989B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 35.18
- f_number: 3.07 to 5.74
- half_field_deg: 32.89 to 6.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 5.15 to 35.18 mm at
f/3.07 to 5.74, with a half field of 32.89 to 6.29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d22 | d24 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.07 | 32.89 | 0.97 | 2.7 | 17.69 | 0.97 | 8.76 | 5.77 | 0.502132 |
| 2 | 16.71 | 4.79 | 13.05 | 8.64 | 1.67 | 4.28 | 6.39 | 16.54 | 5.98 | 0.501773 |
| 3 | 35.18 | 5.74 | 6.29 | 15.43 | 0.98 | 0.3 | 12.1 | 15.77 | 5.02 | 0.517825 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.84 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 23.085 | 3.2 | 1.55332 / 71.7 | element 2 |
| 3 | 219.562 | 0.1 | air |  |
| 4 | 29.929 | 1.7 | 1.6968 / 55.5 | element 3 |
| 5 | 137.857 | d5 | air |  |
| 6 | -458.44 | 1.05 | 1.84954 / 40.1 | element 4 |
| 7 | 6.96 | 3.66 | air | asphere |
| 8 | -10.889 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 827.269 | 0.1 | air |  |
| 10 | 33.8 | 1.7 | 1.94595 / 18 | element 6 |
| 11 | -24.698 | d11 | air |  |
| 12 | infinity | 9.5 | 1.834 / 37.2 |  |
| 13 | infinity | 1.03 | air |  |
| 14 | -9.467 | 0.6 | 1.48749 / 70.2 | element 7 |
| 15 | -11.446 | d15 | air |  |
| 16 | 9.241 | 2.35 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -41.011 | 1 | air | asphere |
| 18 | infinity | 1 | air | stop |
| 19 | 19.669 | 0.6 | 1.84666 / 23.9 | element 9 |
| 20 | 8.446 | 1.23 | air |  |
| 21 | 14.484 | 2 | 1.48749 / 70.2 | element 10, asphere |
| 22 | -22.344 | d22 | air |  |
| 23 | -39.402 | 0.7 | 1.55332 / 71.7 | element 11 |
| 24 | 29.97 | d24 | air |  |
| 25 | 16.444 | 2.8 | 1.55332 / 71.7 | element 12 |
| 26 | -23.252 | 0.6 | 1.7725 / 49.6 | element 13 |
| 27 | -40.048 | d27 | air |  |
| 28 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.5 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.109678 | -4.44213E-05 | -6.06895E-07 | 0 |
| 16 | -1.32529 | 8.46085E-05 | -1.95426E-07 | -5.16392E-10 |
| 17 | 22.1785 | 8.92541E-05 | 0 | 0 |
| 21 | -1.0004 | -3.56047E-05 | 5.224E-08 | -2.1928E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.89 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 16.71 | mm | 0.0668 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.05 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 35.18 | mm | 0.141 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.29 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.9531): the printed height is that without distortion.
