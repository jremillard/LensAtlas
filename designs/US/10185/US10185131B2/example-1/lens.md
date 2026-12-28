# Zoom lens, 7 elements, 14.79 to 42.52 mm, f/3.5 to 5.5

- lens: US10185131B2/example-1
- source: US10185131B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.79 to 42.52
- f_number: 3.5 to 5.5
- half_field_deg: 40.73 to 14.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 7 elements and 5 aspheric surfaces. The focal length is 14.79 to
42.52 mm at f/3.5 to 5.5, with a half field of 40.73 to 14.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 14.79 | 3.5 | 40.725 | 15.39 | 5.55 | 3.25 |
| 2 | 24.93 | 4.6 | 24 | 5.67 | 4.28 | 10.34 |
| 3 | 42.52 | 5.5 | 14.555 | 0.7 | 1.67 | 25.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -551.041 | 0.8 | 1.80139 / 45.45 | element 1 |
| 2 | 13.15 | 3.5 | air |  |
| 3 | 15.705 | 2.59 | 1.63493 / 23.9 | element 2 |
| 4 | 33.11 | d4 | air |  |
| 5 | 11.433 | 3.74 | 1.7432 / 49.34 | element 3, asphere |
| 6 | -35.917 | 1 | air | asphere |
| 7 | infinity | 1 | air | stop |
| 8 | -47.718 | 0.8 | 1.90366 / 31.32 | element 4 |
| 9 | 8.733 | 4 | 1.497 / 81.61 | element 5 |
| 10 | -11.341 | d10 | air |  |
| 11 | -37.072 | 3.3 | 1.63493 / 23.9 | element 6, asphere |
| 12 | -13.586 | 2.5 | air |  |
| 13 | -8.492 | 1 | 1.53071 / 55.69 | element 7, asphere |
| 14 | 67.596 | d14 | air | asphere |
| 15 | infinity | 3 | 1.51633 / 64.14 |  |
| 16 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -5.74668E-05 | -2.85515E-07 | 0 |
| 6 | 0.225 | 9.81038E-05 | -9.17744E-08 | 0 |
| 11 | 0 | 5.10472E-06 | 1.06606E-06 | 0 |
| 13 | 0 | 6.39301E-06 | 7.09436E-07 | 0 |
| 14 | 0 | -3.88771E-05 | 1.00042E-06 | -4.58923E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.79 | mm | 0.0592 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.725 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.93 | mm | 0.0997 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 42.52 | mm | 0.17 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
