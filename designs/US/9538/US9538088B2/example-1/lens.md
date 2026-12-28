# Zoom lens, 16 elements, 16.48 to 67.9 mm, f/4.12

- lens: US9538088B2/example-1
- source: US9538088B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 67.9
- f_number: 4.12
- half_field_deg: 40.75 to 11.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 6 aspheric surfaces. The focal length is 16.48 to 67.9 mm at f/4.12, with a half field
of 40.75 to 11.81 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d25 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 4.12 | 40.75 | 1 | 12.717 | 5.025 | 5.437 | 4.563 | 14.754 |
| 2 | 35 | 4.12 | 22.08 | 13.861 | 5.608 | 2.073 | 3.829 | 6.171 | 28.957 |
| 3 | 67.9 | 4.12 | 11.81 | 28.117 | 1.6 | 1.001 | 2.502 | 7.498 | 41.773 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.34 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 49.538 | 4.58 | 1.62041 / 60.34 | element 2 |
| 3 | 176.09 | 0.2 | air |  |
| 4 | 46.598 | 4.41 | 1.72916 / 54.67 | element 3 |
| 5 | 155 | d5 | air |  |
| 6 | 74.934 | 1.3 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 11.384 | 5.29 | air | asphere |
| 8 | -96.216 | 0.8 | 1.834 / 37.35 | element 5 |
| 9 | 14.921 | 4.42 | 1.84666 / 23.78 | element 6 |
| 10 | -32.137 | 0.55 | air |  |
| 11 | -20.465 | 0.8 | 1.8208 / 42.71 | element 7 |
| 12 | -64.006 | d12 | air | asphere |
| 13 | infinity | 0.5 | air | stop |
| 14 | 22.009 | 0.8 | 1.90366 / 31.31 | element 8 |
| 15 | 13.031 | 4.25 | 1.7433 / 49.22 | element 9 |
| 16 | -54.421 | 1.41 | air |  |
| 17 | -15.55 | 0.8 | 1.80611 / 40.73 | element 10 |
| 18 | -39.947 | d18 | air |  |
| 19 | 63.402 | 3.49 | 1.6935 / 53.2 | element 11, asphere |
| 20 | -19.063 | 0.25 | air |  |
| 21 | 134.77 | 0.8 | 1.91082 / 35.25 | element 12 |
| 22 | 18.387 | 4.19 | 1.497 / 81.61 | element 13 |
| 23 | -33.222 | 1 | air |  |
| 24 | 41.268 | 2.02 | 1.618 / 63.4 | element 14 |
| 25 | -750 | d25 | air |  |
| 26 | -242.5 | 0.9 | 1.6935 / 53.2 | element 15, asphere |
| 27 | 15.504 | d27 | air | asphere |
| 28 | 34.502 | 3.16 | 1.51742 / 52.15 | element 16 |
| 29 | -150 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.7003E-05 | 2.9207E-07 | -1.4891E-09 | 2.4818E-12 |
| 7 | 0 | -2.2803E-05 | 9.2713E-08 | 3.8834E-09 | 0 |
| 12 | 0 | -3.3902E-05 | 1.4348E-07 | -6.1643E-09 | 4.7703E-11 |
| 19 | -7.4971 | -5.5873E-05 | 2.2331E-07 | -1.6262E-09 | 9.6401E-12 |
| 26 | 0 | -2.8193E-05 | 2.6882E-07 | -2.6307E-09 | 0 |
| 27 | -0.22886 | -4.4572E-05 | 8.5447E-08 | -5.6155E-10 | -1.2462E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
