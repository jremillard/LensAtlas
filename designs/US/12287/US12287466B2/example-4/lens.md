# Zoom lens, 23 elements, 48.27 to 193.09 mm, f/3.33 to 3.57

- lens: US12287466B2/example-4
- source: US12287466B2
- example: Example 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 48.27 to 193.09
- f_number: 3.33 to 3.57
- half_field_deg: 17.4 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 48.27 to 193.09 mm at f/3.33 to 3.57,
with a half field of 17.4 to 4.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 27.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d21 | d26 |
|---|---|---|---|---|---|---|
| 1 | 48.27 | 3.33 | 17.4 | 1.068 | 7.574 | 64.87 |
| 2 | 193.09 | 3.57 | 4.2 | 35.796 | 34.644 | 3.072 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 332.7467 | 2.1 | 1.48749 / 70.24 | element 1 |
| 2 | 58.028 | 1.577 | air |  |
| 3 | 58.0348 | 4.482 | 1.82767 / 23.62 | element 2 |
| 4 | 92.2299 | 7.345 | air |  |
| 5 | -169.0852 | 2 | 1.8515 / 40.78 | element 3 |
| 6 | 275.4204 | 1.142 | air |  |
| 7 | 271.2428 | 6.985 | 1.52654 / 79.82 | element 4 |
| 8 | -103.7184 | 11.536 | air |  |
| 9 | 84.2313 | 2.201 | 1.84787 / 23.45 | element 5 |
| 10 | 53.6814 | 10.046 | 1.43875 / 94.66 | element 6 |
| 11 | 3646.8828 | 0.12 | air |  |
| 12 | 70.4834 | 6.92 | 1.6892 / 54.79 | element 7 |
| 13 | 608.3105 | d13 | air |  |
| 14 | 62.8953 | 5.288 | 1.53763 / 47.95 | element 8 |
| 15 | -121.7422 | 1.2 | 1.85 / 25.78 | element 9 |
| 16 | 39.875 | 5.602 | air |  |
| 17 | -75.7941 | 1.2 | 1.46597 / 90.06 | element 10 |
| 18 | 90.8951 | 0.119 | air |  |
| 19 | 61.3464 | 5.293 | 1.83943 / 23.03 | element 11 |
| 20 | -96.3467 | 1.201 | 1.84142 / 43.86 | element 12 |
| 21 | -327.2169 | d21 | air |  |
| 22 | -130.0849 | 1.01 | 1.79192 / 48.8 | element 13 |
| 23 | 29.4876 | 4.988 | 1.89709 / 29.8 | element 14 |
| 24 | 459.6532 | 0.283 | air |  |
| 25 | -5545.9403 | 1 | 1.9 / 38 | element 15 |
| 26 | 82.2172 | d26 | air |  |
| 27 | infinity | 2 | air | stop |
| 28 | 61.338 | 3.351 | 1.80033 / 47.97 | element 16 |
| 29 | -313.333 | 0.121 | air |  |
| 30 | 34.6721 | 7.546 | 1.43875 / 94.66 | element 17 |
| 31 | -35.0221 | 1.2 | 1.93599 / 27.52 | element 18 |
| 32 | 148.0214 | 7.456 | air |  |
| 33 | 366.0557 | 3.716 | 1.84667 / 23.79 | element 19 |
| 34 | -45.3661 | 3.11 | air |  |
| 35 | 28.0601 | 4.656 | 1.53786 / 56.53 | element 20 |
| 36 | 354.6058 | 1.392 | 1.95375 / 32.32 | element 21 |
| 37 | 22.1048 | 1.027 | air |  |
| 38 | 31.0358 | 2.229 | 1.72944 / 28.53 | element 22 |
| 39 | 61.7411 | 15.731 | air |  |
| 40 | -22.9013 | 1.199 | 1.59114 / 44.96 | element 23 |
| 41 | -54.0501 | 5 | air |  |
| 42 | infinity | 2 | 1.51633 / 64.14 |  |
| 43 | infinity | 27.237 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.27 | mm | 0.193 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 193.09 | mm | 0.772 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
