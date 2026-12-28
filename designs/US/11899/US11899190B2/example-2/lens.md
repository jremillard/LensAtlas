# Zoom lens, 11 elements, 20.805 to 57.63 mm, f/3.57 to 5.81

- lens: US11899190B2/example-2
- source: US11899190B2
- example: Example 2, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.805 to 57.63
- f_number: 3.57 to 5.81
- half_field_deg: 46.69 to 20.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, image capture device, and camera system". It has 11 elements and 4 aspheric surfaces. The
focal length is 20.805 to 57.63 mm at f/3.57 to 5.81, with a half field of 46.69 to 20.32 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 20.8053 | 3.57083 | 46.692 | 0.5 | 19.7087 | 2.9215 | 12.294 |
| 2 | 34.6272 | 4.51102 | 31.9506 | 8.7066 | 8.3001 | 5.9516 | 20.9631 |
| 3 | 57.6301 | 5.80599 | 20.3158 | 25.4486 | 2.5274 | 7.2409 | 36.2231 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.0512 | 3.9852 | 1.58913 / 61.3 | element 1 |
| 2 | 433.2915 | d2 | air |  |
| 3 | 52.4162 | 1.1 | 1.90366 / 31.3 | element 2 |
| 4 | 14.3826 | 9.6762 | air |  |
| 5 | -53.5391 | 3.575 | 1.59283 / 68.6 | element 3 |
| 6 | 17.398 | 8.74 | 1.85883 / 30 | element 4 |
| 7 | -37.416 | 0.4308 | air |  |
| 8 | -31.6882 | 0.8 | 1.85 / 32.4 | element 5 |
| 9 | 204.4024 | d9 | air |  |
| 10 | infinity | 1.4 | air | stop |
| 11 | 18.3208 | 3.54 | 1.80998 / 40.9 | element 6, asphere |
| 12 | 67.3256 | 0.6734 | air | asphere |
| 13 | 36.3845 | 3.315 | 1.497 / 81.6 | element 7 |
| 14 | -36.3845 | 1.8357 | air |  |
| 15 | infinity | 0.6 | 1.8061 / 33.3 | element 8 |
| 16 | 10.2444 | 4.5235 | 1.497 / 81.6 | element 9 |
| 17 | -28.728 | d17 | air |  |
| 18 | -33.6248 | 1.1869 | 1.58313 / 59.5 | element 10, asphere |
| 19 | 191.0158 | d19 | air | asphere |
| 20 | -44.4984 | 2.8302 | 1.92286 / 20.9 | element 11 |
| 21 | -32.7872 | 22.1972 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 0 | 2.37925E-06 | -2.0887E-07 | 1.86643E-09 | -1.36154E-11 | -1.95074E-13 | 0 |
| 12 | 0 | 3.88512E-05 | -2.93102E-07 | 4.60572E-09 | -5.77765E-11 | 0 | 0 |
| 18 | 0 | 2.36793E-04 | -3.8777E-06 | 6.37251E-08 | -7.56853E-10 | 4.93569E-12 | -8.49844E-15 |
| 19 | 0 | 2.39528E-04 | -3.14396E-06 | 2.40725E-08 | 2.5966E-10 | -8.75404E-12 | 6.41106E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.8053 | mm | 0.0832 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.692 deg, position 1 | 19.6 | mm | 0.392 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 34.6272 | mm | 0.139 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 57.6301 | mm | 0.231 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
