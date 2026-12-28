# Zoom lens, 13 elements, 72.09 to 203.44 mm, f/4.12

- lens: US9507169B2/example-6
- source: US9507169B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.09 to 203.44
- f_number: 4.12
- half_field_deg: 10.97 to 3.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 13
elements and 2 aspheric surfaces. The focal length is 72.09 to 203.44 mm at f/4.12, with a half
field of 10.97 to 3.82 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.09 | 4.12 | 10.97 | 1.5 | 18.348 | 14.206 | 16.111 | 20.064 |
| 2 | 119.95 | 4.12 | 6.48 | 60.687 | 14.591 | 9.26 | 21.056 | 17.07 |
| 3 | 203.44 | 4.12 | 3.82 | 90.512 | 1.5 | 2.52 | 27.796 | 17.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.791 | 2.944 | 1.5168 / 64.2 | element 1 |
| 2 | 422.646 | 0.2 | air |  |
| 3 | 112.717 | 1.5 | 1.7234 / 37.99 | element 2 |
| 4 | 61.198 | 6.903 | 1.497 / 81.61 | element 3 |
| 5 | -582.03 | d5 | air |  |
| 6 | 612.697 | 1 | 1.834 / 37.35 | element 4 |
| 7 | 17.343 | 3.86 | 1.8467 / 23.78 | element 5 |
| 8 | 56.582 | 1.848 | air |  |
| 9 | -64.509 | 1 | 1.8061 / 33.27 | element 6 |
| 10 | -1770.5 | d10 | air |  |
| 11 | 26.284 | 3.431 | 1.9037 / 31.31 | element 7 |
| 12 | 80.671 | 2.315 | air |  |
| 13 | infinity | 1.008 | air | stop |
| 14 | 28.098 | 4.571 | 1.497 / 81.61 | element 8 |
| 15 | -51.823 | 1 | 1.9037 / 31.31 | element 9 |
| 16 | 23.344 | 2.231 | air |  |
| 17 | 23.639 | 5.051 | 1.4971 / 81.56 | element 10, asphere |
| 18 | -32.122 | d18 | air | asphere |
| 19 | 97.955 | 1 | 1.497 / 81.61 | element 11 |
| 20 | 24.498 | d20 | air |  |
| 21 | -76.135 | 2.347 | 1.8467 / 23.78 | element 12 |
| 22 | -34.676 | 9.743 | air |  |
| 23 | -27.107 | 1 | 1.4875 / 70.44 | element 13 |
| 24 | -766.41 | d24 | air |  |
| 25 | infinity | 2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -2.0038E-05 | -1.9478E-08 | -5.8966E-11 | -3.9986E-13 |
| 18 | 0 | 7.8153E-06 | -2.657E-08 | -5.1167E-11 | -4.4465E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.09 | mm | 0.288 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 119.95 | mm | 0.48 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 203.44 | mm | 0.814 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
