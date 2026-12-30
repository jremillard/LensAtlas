# Zoom lens, 18 elements, 16.48 to 33.95 mm, f/4.1

- lens: US8199411B2/example-4
- source: US8199411B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 4.1
- half_field_deg: 54 to 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped therewith
and method for manufacturing the imaging lens". It has 18 elements and 4 aspheric surfaces. The
focal length is 16.48 to 33.95 mm at f/4.1, with a half field of 54 to 31.5 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d12 | d14 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 4.1 | 54 | 29.38 | 4.49 | 3.17 | 12.5 | 38.580767 |
| 2 | 24 | 4.1 | 42 | 12.29 | 6.04 | 6.27 | 5.44 | 50.279793 |
| 3 | 33.95 | 4.1 | 31.5 | 2.1 | 4.72 | 8.65 | 1.25 | 67.093506 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.094 | 3 | 1.76684 / 46.82 | element 1, asphere |
| 2 | 14.301 | 11.26 | air | asphere |
| 3 | -133.42 | 1.55 | 1.883 / 40.76 | element 2 |
| 4 | 227.977 | 2.78 | air |  |
| 5 | -61.001 | 1.5 | 1.883 / 40.76 | element 3 |
| 6 | 52.858 | 0.44 | 1.55389 / 38.09 | element 4 |
| 7 | 96.032 | 1.5 | air | asphere |
| 8 | 41.48 | 6.14 | 1.69895 / 30.13 | element 5 |
| 9 | -69.496 | d9 | air |  |
| 10 | 35.662 | 1.05 | 1.84666 / 23.78 | element 6 |
| 11 | 19.096 | 4.93 | 1.60342 / 38.01 | element 7 |
| 12 | -115.677 | d12 | air |  |
| 13 | 65.732 | 2.83 | 1.51823 / 58.93 | element 8 |
| 14 | -65.732 | d14 | air |  |
| 15 | infinity | 3.22 | air | stop |
| 16 | -144.424 | 2.12 | 1.70154 / 41.17 | element 9 |
| 17 | -30.767 | 1 | 1.883 / 40.76 | element 10 |
| 18 | 36.062 | 2.71 | air |  |
| 19 | -24.016 | 0.8 | 1.883 / 40.76 | element 11 |
| 20 | -40.243 | 0.4 | air |  |
| 21 | 81.135 | 2.62 | 1.84666 / 23.78 | element 12 |
| 22 | -57.748 | d22 | air |  |
| 23 | 31.111 | 7.93 | 1.49782 / 82.51 | element 13 |
| 24 | -39.591 | 1.1 | 1.834 / 37.16 | element 14 |
| 25 | 78.618 | 5.98 | 1.49782 / 82.51 | element 15 |
| 26 | -44.322 | 0.15 | air |  |
| 27 | 39.175 | 1.1 | 1.883 / 40.76 | element 16 |
| 28 | 20.218 | 12.25 | 1.48749 / 70.4 | element 17 |
| 29 | -45.139 | 1.6 | 1.8061 / 40.77 | element 18 |
| 30 | -76.729 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.02E-05 | 1.549E-08 | -2.904E-12 | -5.504E-15 | 3.829E-18 |
| 2 | -0.987 | -6.833E-06 | -4.836E-08 | 1.534E-10 | 0 | 0 |
| 7 | 4.374 | 1.866E-05 | 1.958E-08 | -4.067E-11 | 0 | 0 |
| 30 | 12.944 | 1.097E-05 | 1.562E-08 | -4.875E-11 | 1.846E-13 | -3.267E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.57 | mm | 0.154 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 54.0 deg, position 1 | 21.64 | mm | 0.433 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.25 | mm | 0.201 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.06 | mm | 0.268 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
