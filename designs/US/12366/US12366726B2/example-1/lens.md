# Wide-angle lens, 19 elements, 14.3 mm, f/1.44

- lens: US12366726B2/example-1
- source: US12366726B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.3
- f_number: 1.44
- half_field_deg: 56.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus having the same". It has 19 elements and 4 aspheric surfaces. The focal length is 14.3 mm
at f/1.44, with a half field of 56.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.999 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 19.037 | 6.11 | air |  |
| 3 | 20.524 | 2 | 1.497 / 81.5 | element 2, asphere |
| 4 | 11.924 | 14.53 | air | asphere |
| 5 | -34.204 | 1.4 | 1.497 / 81.5 | element 3 |
| 6 | 66.841 | 6.18 | 1.84666 / 23.8 | element 4 |
| 7 | -43.198 | 1.54 | air |  |
| 8 | -29.354 | 1.2 | 1.94594 / 18 | element 5 |
| 9 | -345.384 | 2.04 | air |  |
| 10 | 76.242 | 5.53 | 2.001 / 29.1 | element 6 |
| 11 | -52.136 | 1 | air |  |
| 12 | -87.065 | 1 | 1.8 / 29.8 | element 7 |
| 13 | 39.112 | 5.88 | 1.53775 / 74.7 | element 8 |
| 14 | -61.329 | 0.15 | air |  |
| 15 | 140.232 | 3.3 | 2.001 / 29.1 | element 9 |
| 16 | -79.219 | 3.27 | air |  |
| 17 | -35.786 | 1 | 1.59551 / 39.2 | element 10 |
| 18 | 56.288 | 1.79 | 1.94594 / 18 | element 11 |
| 19 | 90.764 | 2.39 | air |  |
| 20 | 161.169 | 3.05 | 1.59522 / 67.7 | element 12 |
| 21 | -88.11 | 1 | air |  |
| 22 | infinity | 6.03 | air | stop |
| 23 | -267.436 | 0.8 | 1.65412 / 39.7 | element 13 |
| 24 | 73.925 | 0.15 | air |  |
| 25 | 26.821 | 10.66 | 1.497 / 81.5 | element 14 |
| 26 | -26.956 | 0.9 | 1.72047 / 34.7 | element 15 |
| 27 | -95.816 | 0.15 | air |  |
| 28 | 26.034 | 6.33 | 1.497 / 81.5 | element 16 |
| 29 | -115.808 | 8.7 | air |  |
| 30 | -11385.852 | 2.5 | 1.854 / 40.4 | element 17, asphere |
| 31 | 53.435 | 1 | air | asphere |
| 32 | 39.949 | 6.77 | 1.497 / 81.5 | element 18 |
| 33 | -67.804 | 1.2 | 1.85478 / 24.8 | element 19 |
| 34 | -148.451 | 12.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.41374E-05 | 2.66951E-08 | -7.74059E-11 | 1.77746E-14 |
| 4 | -1.04458 | 2.06945E-06 | 2.4692E-08 | -8.48027E-11 | 0 |
| 30 | 0 | -8.19322E-05 | 1.55857E-07 | 8.01308E-11 | -9.41515E-13 |
| 31 | 0 | -4.83741E-05 | 2.39145E-07 | -5.32181E-11 | -6.89055E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.3 | mm | 0.0572 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 12.15 | mm | 0.0486 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
