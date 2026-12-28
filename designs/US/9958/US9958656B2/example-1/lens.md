# Wide-angle lens, 19 elements, 6.12 mm, f/4.08

- lens: US9958656B2/example-1
- source: US9958656B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.12
- f_number: 4.08
- half_field_deg: 62.01
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 19 elements and 6 aspheric surfaces. The focal length is 6.12 mm at f/4.08, with a
half field of 62.01 degrees.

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
- Half field: 62.01 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.443 | 2 | 1.804 / 46.57 | element 1 |
| 2 | 23 | 6.26 | air |  |
| 3 | 25.382 | 2 | 1.497 / 81.61 | element 2, asphere |
| 4 | 10.6 | 11.4 | air | asphere |
| 5 | 448.751 | 2 | 1.497 / 81.61 | element 3, asphere |
| 6 | 27.675 | 7.33 | air | asphere |
| 7 | -35.532 | 1 | 1.43875 / 94.93 | element 4 |
| 8 | 80.227 | 0.53 | air |  |
| 9 | 87.708 | 2.99 | 1.69895 / 30.13 | element 5 |
| 10 | -69.531 | 24.21 | air |  |
| 11 | 26.3 | 0.8 | 1.762 / 40.1 | element 6 |
| 12 | 7.75 | 2.45 | 1.73077 / 40.51 | element 7 |
| 13 | 46.819 | 6.44 | air | asphere |
| 14 | infinity | 1 | air | stop |
| 15 | 39.718 | 1.7 | 1.8081 / 22.76 | element 8 |
| 16 | -47.39 | 0.84 | air |  |
| 17 | 130.846 | 0.8 | 1.854 / 40.39 | element 9 |
| 18 | 11.091 | 2.32 | 1.497 / 81.61 | element 10 |
| 19 | -33.188 | 1.26 | air |  |
| 20 | -10.408 | 0.5 | 1.64769 / 33.79 | element 11 |
| 21 | -58.774 | 0.2 | air |  |
| 22 | -672.983 | 0.5 | 1.5725 / 57.74 | element 12 |
| 23 | 27.926 | 3.17 | 1.497 / 81.61 | element 13 |
| 24 | -13.89 | 0.2 | air |  |
| 25 | -236.345 | 1.87 | 1.43875 / 94.93 | element 14 |
| 26 | -26.238 | 0.2 | air |  |
| 27 | 29.721 | 0.5 | 1.717 / 47.92 | element 15 |
| 28 | 18.656 | 0.3 | air |  |
| 29 | 18.367 | 4 | 1.43875 / 94.93 | element 16 |
| 30 | -20.562 | 0.69 | air |  |
| 31 | 35.22 | 0.56 | 1.51633 / 64.14 | element 17 |
| 32 | 14.028 | 4.06 | air |  |
| 33 | 35.367 | 0.53 | 1.8061 / 40.92 | element 18 |
| 34 | 18.411 | 0.7 | air |  |
| 35 | 17.853 | 3.86 | 1.51633 / 64.06 | element 19, asphere |
| 36 | -247.728 | 15.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.07909E-05 | -2.02966E-09 | 0 |
| 4 | -1.093 | 4.6959E-06 | -4.70577E-08 | 0 |
| 5 | 0 | 3.2964E-06 | -2.88879E-09 | 0 |
| 6 | 0.051 | 2.39408E-05 | -7.49904E-08 | 2.6714E-10 |
| 13 | 0 | 3.81583E-06 | 1.14549E-07 | 0 |
| 35 | 0 | -3.18526E-05 | 2.34882E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.12 | mm | 0.0245 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 62.01 deg | 10.26 | mm | 0.205 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
