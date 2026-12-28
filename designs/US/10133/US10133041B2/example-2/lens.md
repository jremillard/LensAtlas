# Zoom lens, 13 elements, 4.87 to 129.66 mm, f/1.24 to 4.56

- lens: US10133041B2/example-2
- source: US10133041B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.87 to 129.66
- f_number: 1.24 to 4.56
- half_field_deg: 34.55 to 1.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 4.87 to 129.66 mm at f/1.24
to 4.56, with a half field of 34.55 to 1.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.87 | 1.24 | 34.545 | 0.7 | 22.32 | 10.25 | 6.46 |
| 2 | 23.98 | 2.8 | 7.58 | 15.44 | 7.58 | 2.9 | 13.8 |
| 3 | 129.66 | 4.56 | 1.385 | 21.97 | 1.05 | 14.79 | 1.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.478 | 1.4 | 1.85478 / 24.8 | element 1 |
| 2 | 36.372 | 7.24 | 1.55032 / 75.5 | element 2 |
| 3 | -672.762 | 0.15 | air |  |
| 4 | 38.653 | 3.99 | 1.497 / 81.61 | element 3 |
| 5 | 135.531 | 0.15 | air |  |
| 6 | 23.714 | 4.06 | 1.59282 / 68.63 | element 4 |
| 7 | 64.535 | d7 | air |  |
| 8 | -269.601 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 5.963 | 2.92 | air | asphere |
| 10 | -11.581 | 0.5 | 1.883 / 40.76 | element 6 |
| 11 | 31.642 | 0.1 | air |  |
| 12 | 15.697 | 2 | 1.95906 / 17.47 | element 7 |
| 13 | -29.294 | 0.6 | 1.883 / 40.76 | element 8 |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 14.929 | 5.67 | 1.8061 / 40.88 | element 9, asphere |
| 17 | -44.292 | 0.47 | air | asphere |
| 18 | 33.819 | 0.8 | 2.001 / 29.13 | element 10 |
| 19 | 10.681 | 7.39 | 1.497 / 81.61 | element 11 |
| 20 | -19.333 | 0.5 | air |  |
| 21 | infinity | 0.6 | 2.001 / 29.13 | element 12 |
| 22 | 19.611 | d22 | air |  |
| 23 | 11.171 | 5.9 | 1.497 / 81.61 | element 13, asphere |
| 24 | -19.776 | d24 | air | asphere |
| 25 | infinity | 2.1 | 1.51633 / 64.14 |  |
| 26 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | 7.0431E-04 | -3.10092E-05 | 5.91121E-07 | -4.04644E-09 | 3.05772E-12 | -1.72358E-13 |
| 9 | 0.117 | 7.15193E-04 | -2.50281E-06 | -7.87952E-07 | -3.07315E-08 | 9.07384E-10 | 5.38614E-11 |
| 16 | -1.302 | 7.16092E-06 | 9.06954E-08 | 4.09711E-10 | -9.74176E-12 | 6.87749E-14 | 0 |
| 17 | -1.583 | 6.06033E-05 | -1.13303E-07 | 4.56807E-10 | -2.77046E-12 | 2.55367E-14 | 0 |
| 23 | 0.416 | -1.35326E-04 | -1.30733E-06 | 1.91945E-08 | -8.36914E-10 | 6.31021E-12 | 0 |
| 24 | 0.509 | 6.89041E-05 | 1.52253E-07 | -1.42276E-08 | -1.8173E-10 | 4.72764E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.87 | mm | 0.0195 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.545 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 23.98 | mm | 0.0959 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 129.66 | mm | 0.519 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
