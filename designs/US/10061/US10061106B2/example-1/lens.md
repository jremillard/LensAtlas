# Zoom lens, 17 elements, 12.36 to 97.98 mm, f/4.08

- lens: US10061106B2/example-1
- source: US10061106B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 97.98
- f_number: 4.08
- half_field_deg: 41.52 to 6.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.36 to 97.98 mm at f/4.08,
with a half field of 41.52 to 6.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.08 | 41.525 | 0.72 | 37.65 | 2.44 | 4.87 |
| 2 | 34.62 | 4.08 | 16.87 | 25.09 | 13.89 | 10.11 | 12.72 |
| 3 | 97.98 | 4.08 | 6.06 | 53.6 | 1.3 | 20.2 | 12.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.387 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 67.783 | 7.13 | 1.497 / 81.54 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 61.099 | 5.02 | 1.497 / 81.54 | element 3 |
| 5 | 172.659 | d5 | air |  |
| 6 | 231.854 | 1.65 | 1.88227 / 37.18 | element 4, asphere |
| 7 | 14.124 | 7.35 | air | asphere |
| 8 | -22.507 | 1 | 1.59282 / 68.62 | element 5 |
| 9 | 32.319 | 4.23 | 2.00069 / 25.46 | element 6 |
| 10 | -44.031 | 1.39 | air |  |
| 11 | -21.208 | 1.2 | 1.83481 / 42.73 | element 7 |
| 12 | -40.812 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 24.286 | 4.49 | 1.58253 / 59.32 | element 8, asphere |
| 15 | -700 | 4.37 | air | asphere |
| 16 | 56.643 | 3.37 | 1.497 / 81.54 | element 9 |
| 17 | -56.643 | 0.5 | air |  |
| 18 | 43.59 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.142 | 4.13 | 1.497 / 81.54 | element 11 |
| 20 | 47.223 | 1.2 | air |  |
| 21 | 24.303 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 16.8 | 5.1 | 1.58253 / 59.32 | element 13 |
| 23 | -71.5 | d23 | air | asphere |
| 24 | 188.666 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 11.201 | 3.1 | 1.80809 / 22.76 | element 15 |
| 26 | 18.472 | d26 | air |  |
| 27 | 30 | 1.2 | 2.001 / 29.13 | element 16 |
| 28 | 20.454 | 9.46 | 1.51593 / 64.25 | element 17 |
| 29 | -31.238 | 12.22 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -7.50532E-06 | 1.23396E-07 | -4.26522E-10 | 6.20739E-13 | 0 | 0 |
| 7 | 0 | -3.12688E-05 | 6.45994E-08 | -5.06358E-10 | 1.39139E-11 | -1.22469E-13 | 3.55245E-16 |
| 14 | 0 | -1.21943E-05 | -3.40663E-08 | -3.0461E-11 | 4.72594E-13 | 0 | 0 |
| 15 | 0 | 7.50787E-06 | -4.91245E-08 | 9.97723E-11 | 0 | 0 | 0 |
| 23 | 0 | 7.7695E-06 | -7.45428E-09 | -5.82084E-11 | 0 | 0 | 0 |
| 29 | 0 | 3.64978E-06 | -5.98934E-08 | 1.63111E-10 | -4.69751E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 34.62 | mm | 0.138 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 97.98 | mm | 0.392 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
