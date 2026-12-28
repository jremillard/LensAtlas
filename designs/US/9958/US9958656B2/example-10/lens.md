# Wide-angle lens, 19 elements, 6.11 mm, f/2.88

- lens: US9958656B2/example-10
- source: US9958656B2
- example: Example 10, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.11
- f_number: 2.88
- half_field_deg: 61.27
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 19 elements and 8 aspheric surfaces. The focal length is 6.11 mm at f/2.88, with a
half field of 61.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.275 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.425 | 3 | 1.72916 / 54.68 | element 1 |
| 2 | 26.306 | 7.5 | air |  |
| 3 | 17.448 | 2.85 | 1.497 / 81.61 | element 2, asphere |
| 4 | 7.561 | 13.7 | air | asphere |
| 5 | 21.729 | 1.5 | 1.497 / 81.61 | element 3, asphere |
| 6 | 12.893 | 5.57 | air | asphere |
| 7 | -51.538 | 1.15 | 1.804 / 46.57 | element 4 |
| 8 | 20.865 | 1.7 | air |  |
| 9 | 27.197 | 3.69 | 1.90366 / 31.32 | element 5 |
| 10 | -733.544 | 15.55 | air |  |
| 11 | 253.308 | 2.07 | 1.61772 / 49.81 | element 6 |
| 12 | -42.589 | 1 | air | asphere |
| 13 | 44.082 | 0.78 | 1.7552 / 27.51 | element 7 |
| 14 | 12.857 | 4.04 | 1.6398 / 34.46 | element 8 |
| 15 | 378.385 | 5.76 | air |  |
| 16 | infinity | 1.1 | air | stop |
| 17 | -58.439 | 1.82 | 1.497 / 81.54 | element 9 |
| 18 | -16.206 | 1.44 | air |  |
| 19 | -21.309 | 0.7 | 1.91082 / 35.25 | element 10 |
| 20 | 78.965 | 0.01 | air |  |
| 21 | 31.783 | 2.99 | 1.84666 / 23.78 | element 11 |
| 22 | -19.176 | 0.12 | air |  |
| 23 | -17.598 | 0.7 | 1.90366 / 31.32 | element 12 |
| 24 | 195.353 | 6.37 | air |  |
| 25 | 16.026 | 2.9 | 1.497 / 81.54 | element 13, asphere |
| 26 | -139.738 | 0.1 | air | asphere |
| 27 | 71.053 | 0.72 | 1.83481 / 42.71 | element 14 |
| 28 | 15.246 | 4.42 | 1.497 / 81.61 | element 15 |
| 29 | -36.26 | 0.1 | air |  |
| 30 | 36.717 | 5.5 | 1.43875 / 94.93 | element 16 |
| 31 | -13.883 | 0.1 | air |  |
| 32 | -28.774 | 0.71 | 1.51823 / 58.9 | element 17 |
| 33 | 13.805 | 5.16 | 1.497 / 81.54 | element 18 |
| 34 | -31.841 | 0.3 | air |  |
| 35 | -39.432 | 1.01 | 1.6935 / 53.18 | element 19 |
| 36 | 111.173 | 14.6 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.955 | -3.79095E-05 | -3.24438E-08 | 2.92944E-10 | -4.82184E-13 | 3.02433E-16 |
| 4 | -0.894 | 3.55903E-05 | -1.7644E-07 | -2.11083E-09 | 2.68243E-12 | 7.6334E-15 |
| 5 | -1.557 | -1.79704E-04 | 2.92287E-07 | 2.35566E-09 | -1.0363E-11 | 1.25767E-14 |
| 6 | -6.619 | 8.04992E-05 | -3.19281E-06 | 4.40368E-08 | -2.60172E-10 | 6.62983E-13 |
| 12 | 0 | 8.26189E-07 | 2.20076E-08 | 1.74523E-11 | 2.88681E-13 | 0 |
| 25 | 0 | -3.70907E-05 | 7.55536E-07 | 1.28139E-09 | 9.42729E-11 | 0 |
| 26 | 0 | 6.11474E-05 | 1.03197E-06 | 3.75171E-09 | 1.52568E-10 | 0 |
| 36 | 0 | 8.86652E-05 | 3.19556E-07 | -2.15373E-09 | 7.25268E-11 | -4.18521E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.11 | mm | 0.0244 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 61.275 deg | 10.19 | mm | 0.204 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
