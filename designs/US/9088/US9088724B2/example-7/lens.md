# Zoom lens, 12 elements, 4.55 to 113.65 mm, f/3.25 to 7.15

- lens: US9088724B2/example-7
- source: US9088724B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 113.65
- f_number: 3.25 to 7.15
- half_field_deg: 40.56 to 1.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 7 aspheric surfaces. The focal length is 4.55 to 113.65 mm at f/3.25
to 7.15, with a half field of 40.56 to 1.93 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.25 | 40.565 | 0.45 | 20.77 | 2.15 | 3 | 4.51 |
| 2 | 21.72 | 5.46 | 9.52 | 13.14 | 6.87 | 6.4 | 8.32 | 4.92 |
| 3 | 113.65 | 7.15 | 1.93 | 27.39 | 0.1 | 8.53 | 10.52 | 1.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.628 | 0.7 | 1.91082 / 35.25 | element 1 |
| 2 | 21.986 | 0.1 | air |  |
| 3 | 15.69 | 4.1 | 1.55087 / 71.79 | element 2, asphere |
| 4 | -41.939 | d4 | air | asphere |
| 5 | -32.01 | 0.39 | 1.883 / 40.76 | element 3 |
| 6 | 6.924 | 1.53 | air |  |
| 7 | 36.748 | 0.4 | 1.7432 / 49.29 | element 4, asphere |
| 8 | 12.347 | 0.1 | air |  |
| 9 | 11.062 | 1.95 | 1.94595 / 17.98 | element 5 |
| 10 | -4083.155 | 0.5 | air |  |
| 11 | -21.333 | 0.41 | 1.83481 / 42.71 | element 6 |
| 12 | 191.16 | d12 | air |  |
| 13 | infinity | 0.2 | air | stop |
| 14 | 6.121 | 2.06 | 1.6779 / 54.89 | element 7, asphere |
| 15 | -26.116 | 0.04 | air | asphere |
| 16 | 9.978 | 1.69 | 1.52249 / 59.84 | element 8 |
| 17 | -8.574 | 0.38 | 1.91082 / 35.25 | element 9 |
| 18 | 5.449 | 0.27 | air |  |
| 19 | 7.954 | 1.56 | 1.5311 / 55.91 | element 10 |
| 20 | -10.22 | d20 | air |  |
| 21 | 98.285 | 0.36 | 1.5311 / 55.91 | element 11 |
| 22 | 4.892 | d22 | air |  |
| 23 | -544.817 | 2.45 | 1.5311 / 55.91 | element 12, asphere |
| 24 | -6.977 | d24 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.33331E-05 | -8.82086E-08 | -3.7985E-10 |
| 4 | 0 | 5.65699E-06 | -3.83298E-08 | 0 |
| 7 | 0 | 3.44232E-04 | 1.57622E-06 | 1.91155E-07 |
| 14 | 0 | -2.33678E-04 | 1.0943E-06 | -7.33405E-09 |
| 15 | 0 | 2.47542E-04 | -2.25993E-07 | 0 |
| 23 | 0 | -1.94039E-04 | -6.12963E-06 | 0 |
| 24 | -2.234 | -5.41577E-04 | -2.49015E-06 | -1.59781E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.565 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 21.72 | mm | 0.0869 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 113.65 | mm | 0.455 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
