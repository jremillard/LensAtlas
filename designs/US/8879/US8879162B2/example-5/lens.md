# Zoom lens, 6 elements, 5.01 to 19.25 mm, f/2.95 to 6.69

- lens: US8879162B2/example-5
- source: US8879162B2
- example: Example 5, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.01 to 19.25
- f_number: 2.95 to 6.69
- half_field_deg: 42.03 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 5.01 to 19.25 mm at
f/2.95 to 6.69, with a half field of 42.03 to 11.1 degrees. The table gives 3 positions.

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
| 1 | 5.01 | 2.95 | 42.035 | 10.62 | 2.37 | 3.92 |
| 2 | 9.57 | 4.19 | 21.86 | 4.32 | 8.1 | 3.34 |
| 3 | 19.25 | 6.69 | 11.095 | 0.5 | 18.46 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.721 | 0.2 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 4.902 | 1.45 | air | asphere |
| 3 | 7.725 | 1.6 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14 | d4 | air | asphere |
| 5 | infinity | 0.74 | air | stop |
| 6 | 4.387 | 1.43 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -11.644 | 0.1 | air | asphere |
| 8 | 7.644 | 1.21 | 1.58313 / 59.38 | element 4 |
| 9 | -15.93 | 0.4 | 1.64769 / 33.79 | element 5 |
| 10 | 3.154 | d10 | air |  |
| 11 | -96.588 | 1.78 | 1.53071 / 55.69 | element 6 |
| 12 | -8.442 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.28899E-03 | -6.37925E-05 | 1.51529E-06 | -1.52648E-08 |
| 2 | -0.527 | 9.7135E-04 | 3.37846E-05 | -2.05316E-06 | 0 |
| 3 | 0 | -9.12718E-04 | 0 | 0 | 0 |
| 4 | 0 | -9.95014E-04 | -2.7605E-05 | 1.4764E-06 | -2.0923E-08 |
| 6 | 0.37 | -2.31889E-03 | -8.42149E-06 | -2.36917E-05 | 0 |
| 7 | 0 | 4.36788E-04 | 4.73162E-05 | -2.08166E-05 | 0 |
| 12 | 0 | 6.34942E-04 | -1.39741E-05 | 4.07374E-07 | -4.92068E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.01 | mm | 0.02 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.57 | mm | 0.0383 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 19.25 | mm | 0.077 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
