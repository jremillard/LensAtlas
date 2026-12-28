# Zoom lens, 13 elements, 8.16 to 24.63 mm, f/4.08

- lens: US11221463B2/example-11
- source: US11221463B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.16 to 24.63
- f_number: 4.08
- half_field_deg: 57.22 to 24.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 8 aspheric surfaces. The focal length is 8.16 to 24.63 mm at f/4.08,
with a half field of 57.22 to 24.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d9 | d19 |
|---|---|---|---|---|---|---|
| 1 | 8.16 | 4.08 | 57.215 | 25.5 | 26.19 | 1 |
| 2 | 14.18 | 4.08 | 38.475 | 8.11 | 13.88 | 14.95 |
| 3 | 24.63 | 4.08 | 24.025 | 0.3 | 5.6 | 37.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.04 | 2.4 | 1.7725 / 49.6 | element 1 |
| 2 | 17.951 | 2 | air |  |
| 3 | 19.797 | 2.5 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 10.828 | 13.59 | air | asphere |
| 5 | -34.342 | 1.8 | 1.437 / 95.1 | element 3 |
| 6 | 36.679 | 5.37 | 1.90043 / 37.37 | element 4 |
| 7 | -612.823 | d7 | air |  |
| 8 | 45.801 | 3.61 | 1.55332 / 71.68 | element 5, asphere |
| 9 | 747.899 | d9 | air | asphere |
| 10 | infinity | 1.3 | air | stop |
| 11 | 15.578 | 6.42 | 1.497 / 81.54 | element 6, asphere |
| 12 | -56.178 | 2.26 | air | asphere |
| 13 | 32.341 | 1.84 | 1.437 / 95.1 | element 7 |
| 14 | 307.297 | 1 | 1.816 / 46.62 | element 8 |
| 15 | 18.998 | 1 | air |  |
| 16 | 31.418 | 4.78 | 1.497 / 81.61 | element 9 |
| 17 | -10.524 | 0.9 | 1.816 / 46.62 | element 10 |
| 18 | 19.769 | 4.31 | 1.54072 / 47.23 | element 11 |
| 19 | -15.373 | d19 | air |  |
| 20 | 44.567 | 4.8 | 1.4971 / 81.56 | element 12, asphere |
| 21 | -42.028 | 1 | air | asphere |
| 22 | -36.214 | 1.5 | 2.001 / 29.13 | element 13 |
| 23 | -65.843 | 15.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.70203E-05 | -1.3383E-07 | 2.49245E-10 | -7.95655E-13 |
| 4 | -0.791 | 3.20127E-05 | 9.74838E-09 | -1.47651E-09 | 1.84576E-12 |
| 8 | 0 | -5.06749E-06 | 8.63869E-08 | 0 | 0 |
| 9 | 0 | -1.4548E-07 | 9.2358E-08 | 0 | 0 |
| 11 | 0 | -1.21921E-05 | 2.46107E-08 | -3.0332E-10 | 0 |
| 12 | 0 | 1.96033E-05 | -3.1954E-08 | -3.28292E-10 | 0 |
| 20 | 0 | 7.22172E-06 | 2.58208E-08 | 0 | 0 |
| 21 | 0 | 1.66799E-05 | -6.75995E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.215 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 14.18 | mm | 0.0567 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 24.63 | mm | 0.0985 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
