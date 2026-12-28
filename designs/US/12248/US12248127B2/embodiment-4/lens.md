# Zoom lens, 13 elements, 20.6 to 38.798 mm, f/2.91

- lens: US12248127B2/embodiment-4
- source: US12248127B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 38.798
- f_number: 2.91
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and image device". It has 13 elements and
6 aspheric surfaces. The focal length is 20.6 to 38.798 mm at f/2.91. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 | d18 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.6 | 2.91 | not given | 18.15 | 9.826 | 2.485 | 5.891 | 13 |
| 2 | 28.299 | 2.91 | not given | 8.523 | 5.577 | 2.201 | 6.176 | 20.613 |
| 3 | 38.798 | 2.91 | not given | 1.167 | 1.656 | 3.055 | 5.322 | 28.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.537 | 1.5 | 1.83481 / 42.72 | element 1 |
| 2 | 19.564 | 6.7 | air |  |
| 3 | 248.211 | 2 | 1.53116 / 56.04 | element 2, asphere |
| 4 | 69.396 | 6.5 | air | asphere |
| 5 | -77.13 | 1 | 1.497 / 81.61 | element 3 |
| 6 | 36.985 | 0.2 | air |  |
| 7 | 32.778 | 4.8 | 1.69895 / 30.05 | element 4 |
| 8 | 354.9 | d8 | air |  |
| 9 | 39.796 | 4 | 1.8042 / 46.5 | element 5 |
| 10 | -102.483 | 3 | air |  |
| 11 | -45.84 | 1 | 1.8061 / 33.27 | element 6 |
| 12 | 387.849 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 110.503 | 3.6 | 1.4971 / 81.56 | element 7, asphere |
| 15 | -52.666 | 0.2 | air | asphere |
| 16 | 28.82 | 1 | 1.8 / 29.84 | element 8 |
| 17 | 18.687 | 9.1 | 1.497 / 81.61 | element 9 |
| 18 | -26.236 | d18 | air |  |
| 19 | -307.118 | 0.8 | 1.5168 / 64.2 | element 10 |
| 20 | 19.117 | d20 | air |  |
| 21 | 32.733 | 8.5 | 1.497 / 81.61 | element 11 |
| 22 | -20.706 | 0.2 | air |  |
| 23 | -44.608 | 1 | 1.48749 / 70.44 | element 12 |
| 24 | 48.669 | 5.15 | air |  |
| 25 | -50.417 | 1.5 | 1.6935 / 53.2 | element 13, asphere |
| 26 | -326.071 | d26 | air | asphere |
| 27 | infinity | 2.5 | 1.5168 / 64.17 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 104.338 | 5.87363E-05 | -1.68656E-07 | 3.92096E-10 | -3.8866E-13 | -4.35876E-16 |
| 4 | 13.765 | 5.19123E-05 | -1.79933E-07 | 2.67402E-10 | -4.97263E-14 | -1.78065E-15 |
| 14 | 0 | -2.43348E-05 | 2.46966E-09 | 3.49774E-10 | -5.56209E-14 | 1.7216E-15 |
| 15 | 0 | 4.73268E-06 | 3.11665E-08 | 4.83439E-10 | -8.48951E-13 | 4.25586E-15 |
| 25 | 0 | -1.6982E-04 | 6.54018E-07 | -2.52374E-09 | 1.04924E-11 | -2.16956E-14 |
| 26 | 0 | -1.36399E-04 | 7.60055E-07 | -2.54843E-09 | 7.67085E-12 | -1.15934E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 28.299 | mm | 0.113 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 38.798 | mm | 0.155 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 21.633 mm at position 1: no field angle is given for it.
- Image height 21.633 mm at position 2: no field angle is given for it.
- Image height 21.633 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
