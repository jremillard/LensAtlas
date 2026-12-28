# Zoom lens, 21 elements, 4.85 to 173.42 mm, f/1.66 to 4

- lens: US10656399B2/example-5
- source: US10656399B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 173.42
- f_number: 1.66 to 4
- half_field_deg: 34.35 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 21 elements and 3 aspheric surfaces. The focal length is
4.85 to 173.42 mm at f/1.66 to 4, with a half field of 34.35 to 1.02 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d18 | d26 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 1.66 | 34.35 | 0.6 | 42.45 | 26.8 | 5.63 |
| 2 | 28.43 | 2.84 | 6.205 | 38.06 | 12.07 | 8.65 | 16.7 |
| 3 | 173.42 | 4 | 1.02 | 53.86 | 1.15 | 16.92 | 3.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.483 | 1.46 | 1.7725 / 49.6 | element 1 |
| 2 | 64.203 | 9 | 1.43875 / 94.93 | element 2 |
| 3 | -547.013 | 0.2 | air |  |
| 4 | 1220.09 | 1 | 1.741 / 52.64 | element 3 |
| 5 | 70.964 | 8 | 1.43875 / 94.93 | element 4 |
| 6 | -267.202 | 0.1 | air |  |
| 7 | 64.797 | 6.61 | 1.43875 / 94.93 | element 5 |
| 8 | -455.598 | 0.1 | air |  |
| 9 | 46.412 | 5.17 | 1.55032 / 75.5 | element 6 |
| 10 | 132.392 | d10 | air |  |
| 11 | 900.702 | 1.1 | 1.85135 / 40.1 | element 7, asphere |
| 12 | 8.116 | 4.62 | air |  |
| 13 | -11.997 | 0.52 | 1.64 / 60.08 | element 8 |
| 14 | 71.545 | 0.2 | air |  |
| 15 | 30.965 | 2.4 | 1.92119 / 23.96 | element 9 |
| 16 | -28.834 | 1.02 | air |  |
| 17 | -14.153 | 0.5 | 1.43875 / 94.93 | element 10 |
| 18 | -32.035 | d18 | air |  |
| 19 | infinity | 1.1 | air | stop |
| 20 | 26.308 | 5 | 1.497 / 81.54 | element 11, asphere |
| 21 | -25.546 | 0.2 | air | asphere |
| 22 | 120 | 0.7 | 1.7725 / 49.6 | element 12 |
| 23 | 40 | 4.2 | 1.43875 / 94.93 | element 13 |
| 24 | -24.6 | 0.4 | air |  |
| 25 | -41.272 | 0.6 | 1.72916 / 54.68 | element 14 |
| 26 | 55.656 | d26 | air |  |
| 27 | 32.169 | 3.5 | 1.43875 / 94.93 | element 15 |
| 28 | -27.075 | 0.1 | air |  |
| 29 | 21.518 | 3.15 | 1.43875 / 94.93 | element 16 |
| 30 | -26.046 | 0.6 | 1.834 / 37.16 | element 17 |
| 31 | -230.434 | d31 | air |  |
| 32 | 27.145 | 0.7 | 1.816 / 46.62 | element 18 |
| 33 | 7 | 3.39 | 1.53172 / 48.84 | element 19 |
| 34 | 357.399 | 0.8 | air |  |
| 35 | 12.107 | 0.8 | 1.72916 / 54.68 | element 20 |
| 36 | 7 | 2.5 | 1.43875 / 94.93 | element 21 |
| 37 | 57.152 | 2.17 | air |  |
| 38 | infinity | 2.12 | 1.51633 / 64.14 |  |
| 39 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 5.94401E-05 | -3.08338E-07 | 2.85261E-10 |
| 20 | 0 | -1.84266E-05 | -1.20098E-08 | 0 |
| 21 | 0 | 3.02711E-05 | -9.09733E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.35 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 28.43 | mm | 0.114 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 173.42 | mm | 0.694 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
