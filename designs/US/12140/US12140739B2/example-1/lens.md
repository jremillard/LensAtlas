# Zoom lens, 18 elements, 24.8 to 67.9 mm, f/2.92

- lens: US12140739B2/example-1
- source: US12140739B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.8 to 67.9
- f_number: 2.92
- half_field_deg: 42.57 to 17.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 18 elements and 4 aspheric surfaces. The focal
length is 24.8 to 67.9 mm at f/2.92, with a half field of 42.57 to 17.06 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d26 | d30 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.8 | 2.92 | 42.57 | 2 | 18.977 | 9.078 | 2.614 | 7.108 | 3.198 | 13.080984 |
| 2 | 50 | 2.92 | 22.6 | 20.511 | 5.779 | 3.248 | 2.197 | 7.282 | 9.812 | 25.531918 |
| 3 | 67.9 | 2.92 | 17.06 | 30.687 | 2 | 2 | 2.001 | 6.363 | 13.117 | 33.88656 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11820.305 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 254.8436 | 3.832 | 1.59319 / 67.9 | element 2 |
| 3 | 1938.986 | 0.2 | air |  |
| 4 | 81.3609 | 6.634 | 1.816 / 46.59 | element 3 |
| 5 | 717.8392 | d5 | air |  |
| 6 | 170.2224 | 2 | 1.67798 / 54.89 | element 4, asphere |
| 7 | 19.0228 | 8.03 | air |  |
| 8 | -102.7918 | 1.2 | 1.59319 / 67.9 | element 5 |
| 9 | 39.9274 | 0.2 | air |  |
| 10 | 30.7705 | 3.844 | 1.85 / 27.03 | element 6 |
| 11 | 120.745 | 4.556 | air |  |
| 12 | -26.699 | 1.2 | 1.603 / 65.44 | element 7 |
| 13 | -48.194 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 51.8883 | 3.971 | 1.90265 / 35.73 | element 8 |
| 16 | -335.1012 | 0.2 | air |  |
| 17 | 34.2757 | 7.394 | 1.49782 / 82.57 | element 9 |
| 18 | -32.4829 | 1.3 | 1.816 / 46.59 | element 10 |
| 19 | 124.5969 | d19 | air |  |
| 20 | 73.3752 | 4.605 | 1.82098 / 42.5 | element 11, asphere |
| 21 | -40.9497 | 0.222 | air |  |
| 22 | -60.6253 | 1.2 | 1.85478 / 24.8 | element 12 |
| 23 | 23.235 | 6.747 | 1.49782 / 82.57 | element 13 |
| 24 | -68.9735 | 0.93 | air |  |
| 25 | 51.1526 | 5.532 | 1.80604 / 40.74 | element 14 |
| 26 | -59.8674 | d26 | air | asphere |
| 27 | 364.3227 | 3.545 | 1.94595 / 17.98 | element 15 |
| 28 | -58.9057 | 0.2 | air |  |
| 29 | -87.4737 | 1.2 | 1.7725 / 49.62 | element 16 |
| 30 | 26.6831 | d30 | air |  |
| 31 | -54.3769 | 1.3 | 1.9515 / 29.83 | element 17, asphere |
| 32 | 226.2913 | d32 | air |  |
| 33 | 84.9939 | 5.357 | 1.83481 / 42.73 | element 18 |
| 34 | -133.1562 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.79734E-06 | -1.48626E-09 | 2.33651E-12 | -3.91747E-17 |
| 20 | 0 | -1.24053E-05 | 2.41375E-10 | 1.23614E-11 | -2.66251E-14 |
| 26 | 0 | 1.94712E-06 | -7.52657E-09 | -2.53945E-12 | 9.10643E-15 |
| 31 | 0 | -5.72467E-06 | -2.8579E-08 | 9.21679E-11 | -4.86764E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.8 | mm | 0.0992 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.08 | mm | 0.0523 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.57 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.53 | mm | 0.102 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.89 | mm | 0.136 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
