# Zoom lens, 7 elements, 4.83 to 18.54 mm, f/2.98 to 6.68

- lens: US8879162B2/example-14
- source: US8879162B2
- example: Example 14, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.83 to 18.54
- f_number: 2.98 to 6.68
- half_field_deg: 43.52 to 11.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 8 aspheric surfaces. The focal length is 4.83 to 18.54 mm at
f/2.98 to 6.68, with a half field of 43.52 to 11.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.83 | 2.98 | 43.515 | 11.35 | 2.54 | 2.9 |
| 2 | 9.2 | 4.23 | 22.19 | 4.86 | 7.88 | 2.3 |
| 3 | 18.54 | 6.68 | 11.24 | 0.75 | 17.41 | 2.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.334 | 0.97 | 1.5311 / 55.91 | element 1, asphere |
| 2 | 4.934 | 1.37 | air | asphere |
| 3 | 7.582 | 1.43 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 13.33 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.384 | 1.35 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -13.102 | 0.1 | air | asphere |
| 8 | 7.153 | 1.42 | 1.58313 / 59.38 | element 4 |
| 9 | -12.442 | 0.41 | 1.64769 / 33.79 | element 5 |
| 10 | 3.061 | d10 | air |  |
| 11 | -53.307 | 1.7 | 1.5311 / 55.91 | element 6 |
| 12 | -7.094 | d12 | air | asphere |
| 13 | -20 | 0.6 | 1.5311 / 55.91 | element 7, asphere |
| 14 | -20 | 0.8 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.64486E-04 | -7.05526E-06 | 5.10694E-08 | 0 |
| 2 | -0.451 | 2.16472E-04 | 2.39148E-05 | -8.64867E-07 | 0 |
| 3 | 0 | -7.91934E-04 | 0 | 0 | 0 |
| 4 | 0 | -1.10785E-03 | 5.66915E-06 | -3.64211E-07 | 5.11188E-09 |
| 6 | -0.119 | -1.14825E-03 | -4.23706E-05 | 7.51943E-06 | 0 |
| 7 | 0 | 8.56046E-04 | -4.09873E-05 | 1.01861E-05 | 0 |
| 12 | 0 | 8.54774E-04 | -2.24206E-05 | 6.69265E-07 | -6.99386E-10 |
| 13 | 0 | -3.35382E-04 | -5.07959E-05 | 2.19598E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.83 | mm | 0.0193 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 9.2 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 18.54 | mm | 0.0742 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
