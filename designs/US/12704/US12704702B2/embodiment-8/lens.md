# Zoom lens, 23 elements, 185 to 582 mm, f/5.15 to 6.48

- lens: US12704702B2/embodiment-8
- source: US12704702B2
- example: Numerical Embodiment 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 185 to 582
- f_number: 5.15 to 6.48
- half_field_deg: 6.67 to 2.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and imaging apparatus including
the same". It has 23 elements with spherical surfaces only. The focal length is 185 to 582 mm at
f/5.15 to 6.48, with a half field of 6.67 to 2.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d27 | d32 | d35 | d37 | d39 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 185 | 5.15 | 6.67 | 2.6 | 28.76 | 80.42 | 3.02 | 8.2 | 14.88 | 2 | 43.9 |
| 2 | 300 | 5.7 | 4.12 | 23.85 | 31.57 | 45.22 | 2.84 | 9.79 | 13.16 | 13.45 | 43.9 |
| 3 | 582 | 6.48 | 2.13 | 44.94 | 25.72 | 1.4 | 4.21 | 2.1 | 30.01 | 30.85 | 44.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.049 | 11.59 | 1.48749 / 70.2 | element 1 |
| 2 | -496.261 | 30.48 | air |  |
| 3 | 145.397 | 10.56 | 1.43387 / 95.1 | element 2 |
| 4 | -264.253 | 2 | 1.74951 / 35.3 | element 3 |
| 5 | 691.229 | d5 | air |  |
| 6 | 104.105 | 3 | 1.7552 / 27.5 | element 4 |
| 7 | 168.323 | 1.8 | 1.72916 / 54.7 | element 5 |
| 8 | 89.864 | 3.5 | air |  |
| 9 | 451.643 | 1.65 | 1.83481 / 42.7 | element 6 |
| 10 | 118.638 | d10 | air |  |
| 11 | -113.512 | 1.65 | 1.6968 / 55.5 | element 7 |
| 12 | 90.699 | 2.81 | 1.92119 / 24 | element 8 |
| 13 | 226.24 | d13 | air |  |
| 14 | 90.565 | 6.04 | 1.437 / 95.1 | element 9 |
| 15 | -209.408 | 0.15 | air |  |
| 16 | 59.188 | 6.07 | 1.497 / 81.5 | element 10 |
| 17 | 1009.241 | 0.2 | air |  |
| 18 | 44.835 | 6.63 | 1.497 / 81.5 | element 11 |
| 19 | 2019.829 | 1.5 | 1.91082 / 35.2 | element 12 |
| 20 | 108.557 | 9.77 | air |  |
| 21 | infinity | 7.71 | air | stop |
| 22 | 117.629 | 6.5 | 1.84666 / 23.8 | element 13 |
| 23 | -42.821 | 1.4 | 2.001 / 29.1 | element 14 |
| 24 | 29.226 | 3.38 | air |  |
| 25 | 41.959 | 1.4 | 2.0509 / 26.9 | element 15 |
| 26 | 27.197 | 4.39 | 1.65412 / 39.7 | element 16 |
| 27 | -493.461 | d27 | air |  |
| 28 | 42.301 | 4.96 | 1.59551 / 39.2 | element 17 |
| 29 | -41.477 | 0.2 | air |  |
| 30 | -74.047 | 1.2 | 1.804 / 46.5 | element 18 |
| 31 | 26.655 | 3.4 | 1.65412 / 39.7 | element 19 |
| 32 | 1794.563 | d32 | air |  |
| 33 | 180.718 | 2.25 | 1.6134 / 44.3 | element 20 |
| 34 | -66.401 | 1.2 | 1.59282 / 68.6 | element 21 |
| 35 | 28.364 | d35 | air |  |
| 36 | -42.457 | 1.3 | 1.497 / 81.5 | element 22 |
| 37 | 449.975 | d37 | air |  |
| 38 | -1546.985 | 5.41 | 1.6134 / 44.3 | element 23 |
| 39 | -56.851 | d39 | air |  |
| 40 | infinity | 1.3 | 1.544 / 66.3 |  |
| 41 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 185 | mm | 0.74 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 45.54 | mm | 0.182 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 45.54 | mm | 0.182 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 582 | mm | 2.33 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 46.21 | mm | 0.291 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
