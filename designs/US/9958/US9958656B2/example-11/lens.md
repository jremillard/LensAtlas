# Wide-angle lens, 15 elements, 7.14 mm, f/2.89

- lens: US9958656B2/example-11
- source: US9958656B2
- example: Example 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.14
- f_number: 2.89
- half_field_deg: 56.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 15 elements and 3 aspheric surfaces. The focal length is 7.14 mm at f/2.89, with a
half field of 56.95 degrees.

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
- Half field: 56.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.633 | 2 | 1.816 / 46.62 | element 1 |
| 2 | 28.815 | 7.1 | air |  |
| 3 | 31.077 | 2 | 1.6935 / 53.21 | element 2, asphere |
| 4 | 12.118 | 11.4 | air | asphere |
| 5 | 714.895 | 1.2 | 1.43875 / 94.93 | element 3 |
| 6 | 19.746 | 5 | air |  |
| 7 | 43.962 | 3.5 | 2.001 / 29.13 | element 4 |
| 8 | 430.433 | 2.6 | air |  |
| 9 | 130.145 | 1.2 | 1.43875 / 94.93 | element 5 |
| 10 | 24.661 | 25.21 | air |  |
| 11 | 36.864 | 2.3 | 1.804 / 46.57 | element 6 |
| 12 | -107.817 | 5.29 | air |  |
| 13 | -37.881 | 0.92 | 2.001 / 29.13 | element 7 |
| 14 | -77.92 | 3.91 | air |  |
| 15 | 19.671 | 1.7 | 1.59201 / 67.02 | element 8 |
| 16 | 56.788 | 1.5 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 42.101 | 2.3 | 1.497 / 81.54 | element 9 |
| 19 | -21.523 | 0.7 | air |  |
| 20 | -21.051 | 0.8 | 1.7725 / 49.6 | element 10 |
| 21 | -62.35 | 1.5 | air |  |
| 22 | 101.707 | 0.8 | 1.883 / 40.76 | element 11 |
| 23 | 15.742 | 2.86 | 1.43875 / 94.93 | element 12 |
| 24 | -33.587 | 0.7 | air |  |
| 25 | 23.075 | 1.78 | 1.43875 / 94.93 | element 13 |
| 26 | 569.324 | 1.49 | air |  |
| 27 | -16.29 | 0.8 | 1.64 / 60.08 | element 14 |
| 28 | -186.188 | 1.37 | air |  |
| 29 | 55.335 | 3.5 | 1.59201 / 67.02 | element 15 |
| 30 | -21.314 | 15.05 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.11237E-05 | 1.55779E-08 | -1.38951E-11 | 0 |
| 4 | -0.811 | -2.87459E-05 | -4.47774E-08 | 0 | 0 |
| 30 | 0 | 6.40511E-05 | -2.20568E-07 | 2.90093E-09 | -1.37751E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.0286 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 56.95 deg | 9.84 | mm | 0.197 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 10.066): table and aspheres match the print; real chief ray
  gives 10.07 against printed IH 9.84.
