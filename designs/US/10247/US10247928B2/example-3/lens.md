# Zoom lens, 11 elements, 3.45 to 12.83 mm, f/1.86 to 3.92

- lens: US10247928B2/example-3
- source: US10247928B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 3.45 to 12.83
- f_number: 1.86 to 3.92
- half_field_deg: 47.59 to 13.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus including
the same". It has 11 elements and 6 aspheric surfaces. The focal length is 3.45 to 12.83 mm at
f/1.86 to 3.92, with a half field of 47.59 to 13.79 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 3.45 | 1.86 | 47.595 | 22.93 | 1 | 1.3 | 3.36 |
| 2 | 8.28 | 3.1 | 21.2 | 11.36 | 3.28 | 11.67 | 2.28 |
| 3 | 19.89 | 4.36 | 8.97 | 2.45 | 12.22 | 12.62 | 1.3 |
| 4 | 5.34 | 2.42 | 32.335 | 16.89 | 1.78 | 7.16 | 2.76 |
| 5 | 12.83 | 3.92 | 13.795 | 6.53 | 6.25 | 13.98 | 1.82 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.027 | 1 | 1.7432 / 49.34 | element 1 |
| 2 | 8.213 | 2.38 | air |  |
| 3 | 16.042 | 1.2 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 10.142 | 2.58 | air | asphere |
| 5 | -43.157 | 0.5 | 1.66672 / 48.32 | element 3 |
| 6 | 15.463 | 0.3 | air |  |
| 7 | 13.383 | 2.01 | 1.94595 / 17.98 | element 4 |
| 8 | 40.651 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 13.211 | 2.1 | 1.8061 / 40.92 | element 5, asphere |
| 11 | -29.319 | 1.99 | air | asphere |
| 12 | 100.204 | 0.5 | 1.84666 / 23.78 | element 6 |
| 13 | 8.271 | 3.65 | 1.497 / 81.54 | element 7 |
| 14 | -10.835 | d14 | air |  |
| 15 | -56.749 | 0.5 | 1.497 / 81.54 | element 8 |
| 16 | 10.099 | d16 | air |  |
| 17 | 9.853 | 1.68 | 1.72916 / 54.68 | element 9 |
| 18 | 29.167 | 1.33 | air |  |
| 19 | -10.593 | 0.5 | 1.5927 / 35.31 | element 10 |
| 20 | 11.429 | 0.78 | air |  |
| 21 | 15.172 | 3.36 | 1.8061 / 40.92 | element 11, asphere |
| 22 | -7.758 | d22 | air | asphere |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -6.27987E-04 | 2.29887E-05 | -2.50381E-07 | 1.1038E-09 |
| 4 | 0 | -7.39446E-04 | 2.69435E-05 | -2.21961E-07 | 0 |
| 10 | 0 | -8.41576E-05 | 2.38072E-07 | 0 | 0 |
| 11 | 0 | 1.22495E-04 | 0 | 0 | 0 |
| 21 | 0 | -4.44454E-04 | 1.08826E-05 | -2.50964E-07 | 0 |
| 22 | 0 | 3.48192E-04 | 5.54072E-06 | -1.85546E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.45 | mm | 0.0138 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.595 deg, position 1 | 3.084 | mm | 0.0617 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.28 | mm | 0.0331 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 19.89 | mm | 0.0796 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 5.34 | mm | 0.0214 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 12.83 | mm | 0.0513 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 3.20867). The patent means something else, or the number was misread.
