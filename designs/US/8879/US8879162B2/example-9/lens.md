# Zoom lens, 6 elements, 4.76 to 18.23 mm, f/2.91 to 6.54

- lens: US8879162B2/example-9
- source: US8879162B2
- example: Example 9, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 18.23
- f_number: 2.91 to 6.54
- half_field_deg: 43.49 to 11.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 4.76 to 18.23 mm at
f/2.91 to 6.54, with a half field of 43.49 to 11.71 degrees. The table gives 3 positions.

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
| 1 | 4.76 | 2.91 | 43.495 | 10.84 | 2.37 | 3.77 |
| 2 | 9.08 | 4.09 | 22.96 | 4.42 | 7.63 | 3.45 |
| 3 | 18.23 | 6.54 | 11.71 | 0.72 | 17.8 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.931 | 0.91 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 5.486 | 1.42 | air | asphere |
| 3 | 7.599 | 1.46 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14 | d4 | air | asphere |
| 5 | infinity | 0.74 | air | stop |
| 6 | 4.211 | 1.34 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -11.573 | 0.1 | air | asphere |
| 8 | 7.504 | 1.22 | 1.58313 / 59.38 | element 4 |
| 9 | -11.387 | 0.4 | 1.64769 / 33.79 | element 5 |
| 10 | 3.028 | d10 | air |  |
| 11 | -88.831 | 1.56 | 1.53071 / 55.69 | element 6 |
| 12 | -8.355 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.71115E-03 | -6.656E-05 | 1.28944E-06 | -1.06921E-08 |
| 2 | -0.001 | 1.30967E-03 | 3.98471E-05 | -3.33999E-06 | 0 |
| 3 | 0 | -8.55262E-04 | 0 | 0 | 0 |
| 4 | 0 | -9.95014E-04 | -2.7605E-05 | 1.4764E-06 | -2.0923E-08 |
| 6 | 0.37 | -2.42427E-03 | -1.70165E-05 | -2.34177E-05 | 0 |
| 7 | 0 | 6.3736E-04 | 4.81909E-05 | -1.8545E-05 | 0 |
| 12 | 0 | 6.34942E-04 | -1.39741E-05 | 4.07374E-07 | -4.92068E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 9.08 | mm | 0.0363 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 18.23 | mm | 0.0729 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
