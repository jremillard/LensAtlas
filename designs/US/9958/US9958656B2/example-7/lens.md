# Wide-angle lens, 16 elements, 6.12 mm, f/2.88

- lens: US9958656B2/example-7
- source: US9958656B2
- example: Example 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.12
- f_number: 2.88
- half_field_deg: 61.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 16 elements and 4 aspheric surfaces. The focal length is 6.12 mm at f/2.88, with a
half field of 61.1 degrees.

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
- Half field: 61.105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.821 | 1.75 | 1.816 / 46.62 | element 1 |
| 2 | 23 | 11.06 | air |  |
| 3 | 24.731 | 2 | 1.497 / 81.54 | element 2, asphere |
| 4 | 8.505 | 8.88 | air | asphere |
| 5 | 65.085 | 1.4 | 1.497 / 81.54 | element 3 |
| 6 | 22.582 | 7.72 | air | asphere |
| 7 | -43.136 | 1.15 | 1.91082 / 35.25 | element 4 |
| 8 | 66.088 | 2.39 | air |  |
| 9 | 57.694 | 3.04 | 2.00069 / 25.46 | element 5 |
| 10 | -107.399 | 21.86 | air |  |
| 11 | 25.107 | 0.5 | 1.92286 / 18.9 | element 6 |
| 12 | 11.99 | 3.53 | 1.78472 / 25.68 | element 7 |
| 13 | -194.983 | 4.8 | air |  |
| 14 | infinity | 0.75 | air | stop |
| 15 | 29.226 | 1.85 | 1.43875 / 94.93 | element 8 |
| 16 | -43.198 | 1.5 | air |  |
| 17 | 229.273 | 4.1 | 1.497 / 81.54 | element 9 |
| 18 | -14.418 | 0.38 | air |  |
| 19 | -13.567 | 0.5 | 1.816 / 46.62 | element 10 |
| 20 | 29.367 | 4.25 | air |  |
| 21 | 35.89 | 1.16 | 1.883 / 40.76 | element 11 |
| 22 | 33.343 | 0.1 | air |  |
| 23 | 13.255 | 0.65 | 1.74 / 28.3 | element 12 |
| 24 | 9.293 | 3.49 | 1.43875 / 94.93 | element 13 |
| 25 | 342.739 | 1.26 | air |  |
| 26 | 21.049 | 3.27 | 1.7552 / 27.51 | element 14 |
| 27 | -20.772 | 0.23 | air |  |
| 28 | -27.32 | 0.5 | 1.85026 / 32.27 | element 15 |
| 29 | 10.5 | 4 | 1.55332 / 71.68 | element 16 |
| 30 | -29.453 | 14.39 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.40972E-06 | -1.96312E-07 | 6.33572E-10 | -6.59131E-13 | 0 |
| 4 | -0.781 | 2.71176E-06 | 1.07377E-07 | -1.03654E-08 | 4.69259E-11 | -6.74201E-14 |
| 6 | -19.553 | 2.45719E-04 | -2.71891E-06 | 4.36132E-08 | -3.26819E-10 | 1.23213E-12 |
| 30 | 7.364 | 1.38265E-04 | 8.12349E-08 | 1.19526E-08 | -6.263E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.12 | mm | 0.0245 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 61.105 deg | 10.15 | mm | 0.203 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
