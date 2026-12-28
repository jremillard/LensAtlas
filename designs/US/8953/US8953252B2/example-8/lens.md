# Zoom lens, 8 elements, 4.54 to 20.54 mm, f/3.59 to 6.73

- lens: US8953252B2/example-8
- source: US8953252B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.54 to 20.54
- f_number: 3.59 to 6.73
- half_field_deg: 40.03 to 10.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 5 aspheric surfaces. The focal length is 4.54 to 20.54 mm at f/3.59 to
6.73, with a half field of 40.03 to 10.39 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.54 | 3.59 | 40.03 | 0.3 | 10.84 | 3.61 | 3.99 |
| 2 | 12.45 | 5.8 | 16.94 | 5.12 | 4.34 | 12.41 | 2.05 |
| 3 | 34.61 | 6.73 | 6.105 | 15.59 | 0.1 | 15.28 | 3 |
| 4 | 7.98 | 4.95 | 26.495 | 0.82 | 6.31 | 9.45 | 2.43 |
| 5 | 20.54 | 6.73 | 10.39 | 9.91 | 2.5 | 15.5 | 1.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.948 | 0.7 | 1.63493 / 23.9 | element 1 |
| 2 | 11.663 | 0.1 | air |  |
| 3 | 12.324 | 2.6 | 1.53071 / 55.69 | element 2 |
| 4 | -138.564 | d4 | air |  |
| 5 | 178.657 | 0.29 | 1.788 / 47.37 | element 3 |
| 6 | 5.474 | 1.83 | air |  |
| 7 | -8.986 | 0.6 | 1.53071 / 55.69 | element 4, asphere |
| 8 | 5.43 | 0.1 | air |  |
| 9 | 5.688 | 1.67 | 1.74 / 32 | element 5 |
| 10 | -84.774 | d10 | air | asphere |
| 11 | infinity | 0.2 | air | stop |
| 12 | 3.38 | 1.57 | 1.58313 / 59.38 | element 6, asphere |
| 13 | -19.167 | 0.1 | air |  |
| 14 | 6.08 | 0.7 | 1.63493 / 23.9 | element 7 |
| 15 | 2.639 | d15 | air | asphere |
| 16 | -72.343 | 1.25 | 1.53071 / 55.69 | element 8 |
| 17 | -9.547 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.4 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 3.05574E-04 | 1.1983E-06 | 5.55453E-08 |
| 10 | 0 | 1.90557E-04 | 0 | 0 |
| 12 | 0 | -2.26619E-03 | -2.52093E-04 | 0 |
| 15 | 0 | 1.79548E-03 | 0 | 0 |
| 17 | 0 | 4.19312E-04 | -8.28651E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.54 | mm | 0.0182 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 12.45 | mm | 0.0498 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 34.61 | mm | 0.138 | printed | TABLE-US-00008 or the text next to it |
| f_4 | focal length | position 4 | 7.98 | mm | 0.0319 | printed | TABLE-US-00008 or the text next to it |
| f_5 | focal length | position 5 | 20.54 | mm | 0.0822 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
