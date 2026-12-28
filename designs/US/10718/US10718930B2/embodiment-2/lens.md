# Wide-angle lens, 13 elements, 18.52 mm, f/1.31

- lens: US10718930B2/embodiment-2
- source: US10718930B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.52
- f_number: 1.31
- half_field_deg: 49.44
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Fixed focal length lens and image
pickup apparatus". It has 13 elements and 4 aspheric surfaces. The focal length is 18.52 mm at
f/1.31, with a half field of 49.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 243.506 | 2.32 | 1.61881 / 63.9 | element 1, asphere |
| 2 | 23.259 | 18.73 | air | asphere |
| 3 | -71.369 | 1.88 | 1.804 / 46.6 | element 2 |
| 4 | 53.25 | 1.83 | air |  |
| 5 | 96.579 | 1.55 | 1.89286 / 20.4 | element 3 |
| 6 | 31.82 | 9.12 | 1.6727 / 32.1 | element 4 |
| 7 | -358.338 | 0.38 | air |  |
| 8 | 41.332 | 8.62 | 2.001 / 29.1 | element 5, asphere |
| 9 | -101.071 | 4.6 | air |  |
| 10 | 94.263 | 4.99 | 1.95375 / 32.3 | element 6 |
| 11 | -53.514 | 1.5 | 1.5927 / 35.3 | element 7 |
| 12 | 21.145 | 5.85 | air |  |
| 13 | -97.33 | 1.3 | 1.816 / 46.6 | element 8 |
| 14 | 78.765 | 0.2 | air |  |
| 15 | 30.613 | 8.93 | 1.53775 / 74.7 | element 9 |
| 16 | -39.236 | 1.77 | air |  |
| 17 | infinity | 6.47 | air | stop |
| 18 | -26.049 | 7.55 | 1.53775 / 74.7 | element 10 |
| 19 | -15.799 | 1.28 | 2.0033 / 28.3 | element 11 |
| 20 | -53.733 | 0.24 | air |  |
| 21 | 87.041 | 11.11 | 1.55032 / 75.5 | element 12 |
| 22 | -29.957 | 0.19 | air |  |
| 23 | -261.673 | 6.56 | 1.8208 / 42.7 | element 13, asphere |
| 24 | -36.349 | 38.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -288.243 | 2.53918E-04 | -5.60715E-05 | 1.05587E-05 | -1.30023E-06 | 1.13235E-07 | -6.65573E-09 | 2.44328E-10 |
| 2 | 0 | -5.25304E-07 | 1.58036E-05 | -4.51676E-06 | 3.83224E-07 | -1.429E-08 | 1.79558E-10 | 0 |
| 8 | -4.65362 | -3.58049E-05 | 1.58079E-05 | -3.49377E-06 | 5.95434E-07 | -6.64222E-08 | 3.9689E-09 | -3.41335E-11 |
| 23 | 0 | 0 | -9.57123E-06 | 0 | -1.56569E-09 | 0 | -2.48776E-12 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -4.42776E-12 | -2.15463E-14 | 2.49515E-15 | -2.05118E-17 | -9.49586E-19 | 2.35592E-20 | -1.63526E-22 |
| 2 | 9.10642E-14 | 0 | -1.62442E-16 | 0 | 5.014E-20 | 0 | 0 |
| 8 | -8.41371E-12 | 2.7568E-14 | 4.44778E-14 | -1.95609E-15 | -1.8048E-17 | 2.79012E-18 | -4.79825E-20 |
| 23 | -8.81513E-15 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.52 | mm | 0.0741 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.97 | mm | 0.156 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.44 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
