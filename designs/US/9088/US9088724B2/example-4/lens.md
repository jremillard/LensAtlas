# Zoom lens, 10 elements, 4.55 to 87.43 mm, f/2.8 to 6.61

- lens: US9088724B2/example-4
- source: US9088724B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 87.43
- f_number: 2.8 to 6.61
- half_field_deg: 40.88 to 2.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 8 aspheric surfaces. The focal length is 4.55 to 87.43 mm at f/2.8 to
6.61, with a half field of 40.88 to 2.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 2.8 | 40.885 | 0.45 | 20.11 | 2 | 2.86 | 3.98 |
| 2 | 20.95 | 4.97 | 9.88 | 15.3 | 6.95 | 4.49 | 11.78 | 1.88 |
| 3 | 87.43 | 6.61 | 2.44 | 30.32 | 0.54 | 5.73 | 17 | 1.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.63 | 0.8 | 1.63493 / 23.9 | element 1, asphere |
| 2 | 20.718 | 0.1 | air | asphere |
| 3 | 19.512 | 4.24 | 1.5311 / 55.91 | element 2, asphere |
| 4 | -74.795 | d4 | air | asphere |
| 5 | -85.585 | 0.4 | 2.001 / 29.13 | element 3 |
| 6 | 7.876 | 2.59 | air |  |
| 7 | -9.437 | 0.45 | 1.5311 / 55.91 | element 4, asphere |
| 8 | 20.186 | 0.16 | air |  |
| 9 | 19.51 | 1.62 | 1.94595 / 17.98 | element 5 |
| 10 | -36.109 | d10 | air |  |
| 11 | infinity | 0.66 | air | stop |
| 12 | 6.526 | 2.08 | 1.58313 / 59.38 | element 6, asphere |
| 13 | -32.693 | 1.32 | air | asphere |
| 14 | 12.419 | 0.43 | 1.90366 / 31.32 | element 7 |
| 15 | 4.456 | 3.06 | 1.48749 / 70.23 | element 8 |
| 16 | -20.011 | d16 | air |  |
| 17 | 48.103 | 0.4 | 1.5311 / 55.91 | element 9 |
| 18 | 5.768 | d18 | air |  |
| 19 | 106.839 | 2.06 | 1.5311 / 55.91 | element 10 |
| 20 | -9.631 | d20 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.4 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.10454E-06 | -4.39811E-08 | -3.52996E-10 | 0 |
| 2 | 0 | -1.19227E-05 | -5.88991E-09 | -5.42899E-10 | 0 |
| 3 | 0 | -2.33415E-05 | 2.00844E-08 | -2.04114E-10 | 0 |
| 4 | 0 | -6.95768E-07 | -2.14934E-08 | -3.00803E-11 | 0 |
| 7 | 0 | 1.34479E-04 | 3.2804E-06 | -7.12919E-08 | 0 |
| 12 | 0 | -3.37024E-04 | 9.95054E-06 | -1.33615E-06 | 5.24597E-08 |
| 13 | 0 | 2.53182E-04 | 1.40851E-05 | -1.72563E-06 | 7.58E-08 |
| 20 | 0 | 4.46336E-04 | 1.52757E-05 | -1.30553E-06 | 2.48676E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.885 deg, position 1 | 3.39 | mm | 0.0678 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20.95 | mm | 0.0838 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 87.43 | mm | 0.35 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
