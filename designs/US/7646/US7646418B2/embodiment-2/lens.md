# Zoom lens, 14 elements, 17.02 to 63.42 mm, f/3.6 to 5.23

- lens: US7646418B2/embodiment-2
- source: US7646418B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.02 to 63.42
- f_number: 3.6 to 5.23
- half_field_deg: 38.3 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Image capture apparatus and zoom lens". It has 14
elements and 2 aspheric surfaces. The focal length is 17.02 to 63.42 mm at f/3.6 to 5.23, with a
half field of 38.3 to 11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d18 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 17.02 | 3.6 | 38.3 | 1 | 20.035 | 20.771 | 1.7 |
| 2 | 34.04 | 4.05 | 20.3 | 12.128 | 8.907 | 11.435 | 11.036 |
| 3 | 63.42 | 5.23 | 11.2 | 20.235 | 0.8 | 5.402 | 17.069 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.908 | 3.09 | 1.51742 / 52.2 | element 1 |
| 2 | infinity | 0.2 | air |  |
| 3 | 66.286 | 1.5 | 1.8042 / 46.5 | element 2 |
| 4 | 24.894 | 5.573 | air |  |
| 5 | 87.956 | 1.5 | 1.8042 / 46.5 | element 3 |
| 6 | 32.071 | 5.551 | air |  |
| 7 | infinity | 28.094 | 1.834 / 37.3 |  |
| 8 | infinity | 1 | air |  |
| 9 | 62.786 | 3.881 | 1.7552 / 27.5 | element 4 |
| 10 | -89.544 | 0.2 | air |  |
| 11 | 39.747 | 1 | 1.92286 / 20.9 | element 5 |
| 12 | 21.225 | 5.379 | 1.62041 / 60.3 | element 6 |
| 13 | -82.747 | d13 | air |  |
| 14 | infinity | 1 | 1.883 / 40.8 | element 7 |
| 15 | 28.164 | 3.06 | air |  |
| 16 | -34.4 | 0.9 | 1.883 / 40.8 | element 8 |
| 17 | 19.006 | 2.645 | 1.92286 / 20.9 | element 9 |
| 18 | 100 | d18 | air |  |
| 19 | 40.496 | 2.926 | 1.73077 / 40.5 | element 10, asphere |
| 20 | -88.722 | 2.5 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 74.106 | 4.515 | 1.6935 / 53.2 | element 11, asphere |
| 23 | -21.667 | 1 | 1.84666 / 23.8 | element 12 |
| 24 | -40.381 | d24 | air |  |
| 25 | -16337.01 | 1 | 1.90366 / 31.3 | element 13 |
| 26 | 20 | 5.663 | 1.58144 / 40.9 | element 14 |
| 27 | -78.42 | 1.019 | air |  |
| 28 | infinity | 74.3 | 1.65844 / 50.9 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | -6.7074E-06 | -2.7247E-09 | 1.9894E-11 |
| 22 | 0 | -5.103E-06 | 1.0135E-08 | -4.1407E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.02 | mm | 0.0681 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 34.04 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 63.42 | mm | 0.254 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
