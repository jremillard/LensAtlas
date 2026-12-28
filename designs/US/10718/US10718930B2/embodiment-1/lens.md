# Wide-angle lens, 13 elements, 20.5 mm, f/1.45

- lens: US10718930B2/embodiment-1
- source: US10718930B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.5
- f_number: 1.45
- half_field_deg: 46.54
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Fixed focal length lens and image
pickup apparatus". It has 13 elements and 3 aspheric surfaces. The focal length is 20.5 mm at
f/1.45, with a half field of 46.54 degrees.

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
- Half field: 46.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 280.047 | 2.32 | 1.60311 / 60.6 | element 1, asphere |
| 2 | 24.883 | 17.51 | air |  |
| 3 | -99.771 | 1.88 | 1.788 / 47.4 | element 2 |
| 4 | 47.733 | 1.09 | air |  |
| 5 | 52.034 | 1.55 | 1.89286 / 20.4 | element 3 |
| 6 | 25.001 | 10.58 | 1.74 / 28.3 | element 4 |
| 7 | 116.448 | 0.23 | air |  |
| 8 | 38.596 | 9.98 | 1.9165 / 31.6 | element 5, asphere |
| 9 | -92.636 | 4.6 | air |  |
| 10 | 58.094 | 5.8 | 1.85026 / 32.3 | element 6 |
| 11 | -46.62 | 1.49 | 1.60342 / 38 | element 7 |
| 12 | 19.625 | 5.08 | air |  |
| 13 | -76.613 | 1.3 | 1.65412 / 39.7 | element 8 |
| 14 | 76.613 | 0.2 | air |  |
| 15 | 26.45 | 6.53 | 1.497 / 81.5 | element 9 |
| 16 | -60.404 | 2.22 | air |  |
| 17 | infinity | 7.32 | air | stop |
| 18 | -19.091 | 3.99 | 1.48749 / 70.2 | element 10 |
| 19 | -15.527 | 1.65 | 1.84666 / 23.8 | element 11 |
| 20 | -44.569 | 0.2 | air |  |
| 21 | 100.123 | 8.3 | 1.618 / 63.4 | element 12 |
| 22 | -28.402 | 0.19 | air |  |
| 23 | -116.747 | 6.01 | 1.854 / 40.4 | element 13, asphere |
| 24 | -33.943 | 38.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.67939E-05 | -2.49717E-05 | 8.06146E-06 | -1.20624E-06 | 1.12499E-07 | -6.71315E-09 | 2.432E-10 |
| 8 | -2.548 | -1.50859E-05 | 6.88677E-06 | -2.56182E-06 | 5.14663E-07 | -6.24564E-08 | 3.92487E-09 | -3.11678E-11 |
| 23 | 0 | 0 | -1.19705E-05 | 0 | -2.93407E-09 | 0 | -6.98369E-12 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -4.17725E-12 | -2.99427E-14 | 2.55967E-15 | -1.91367E-17 | -9.63712E-19 | 2.34031E-20 | -1.63231E-22 |
| 8 | -9.30826E-12 | 8.49317E-14 | 4.26623E-14 | -1.87343E-15 | -2.18804E-17 | 2.848E-18 | -4.76121E-20 |
| 23 | -1.35994E-14 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.5 | mm | 0.082 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.32 | mm | 0.153 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.54 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
