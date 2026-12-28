# Camera lens, 12 elements, 48.5 mm, f/1.25

- lens: US10379325B2/example-3
- source: US10379325B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.5
- f_number: 1.25
- half_field_deg: 24.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 48.5 mm at
f/1.25, with a half field of 24.04 degrees.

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
- Half field: 24.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.139 | 3 | 1.58313 / 59.38 | element 1 |
| 2 | 42.089 | 19.77 | air | asphere |
| 3 | -53.697 | 1.7 | 1.68118 / 33.06 | element 2 |
| 4 | 174.909 | 1.32 | air |  |
| 5 | 335.601 | 9.54 | 1.95375 / 32.32 | element 3 |
| 6 | -77.157 | 0.15 | air |  |
| 7 | 54.381 | 14.83 | 1.497 / 81.54 | element 4 |
| 8 | -98.194 | 1.7 | 1.6531 / 35.34 | element 5 |
| 9 | -309.433 | 9.28 | air |  |
| 10 | 38.536 | 11.38 | 1.85135 / 40.1 | element 6, asphere |
| 11 | 757.224 | 2.94 | air | asphere |
| 12 | 342.647 | 2 | 1.70771 / 31.16 | element 7 |
| 13 | 27.587 | 8.58 | air |  |
| 14 | infinity | 7.11 | air | stop |
| 15 | -30.487 | 1.2 | 1.66565 / 35.64 | element 8 |
| 16 | 45.98 | 8.79 | 1.85135 / 40.1 | element 9 |
| 17 | -51.66 | 0.15 | air | asphere |
| 18 | -86.775 | 6.25 | 1.76385 / 48.51 | element 10 |
| 19 | -30.573 | 1.2 | 1.72959 / 32.26 | element 11 |
| 20 | -150.044 | 0.15 | air |  |
| 21 | 166.556 | 7.96 | 1.59522 / 67.74 | element 12 |
| 22 | -41.572 | 38.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -4.96594E-07 | -1.20686E-09 | 2.28496E-12 | -3.08411E-15 | 1.37932E-18 |
| 10 | 0 | 2.32465E-07 | -3.19874E-11 | 1.12169E-12 | -1.72974E-15 | 2.47313E-18 |
| 11 | 0 | 1.6273E-06 | -1.56297E-09 | 2.66301E-12 | -2.32843E-15 | 8.02932E-19 |
| 17 | 0 | 4.94122E-06 | 5.30617E-09 | -8.3019E-12 | 2.55435E-14 | -1.88171E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.5 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.5 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.04 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
