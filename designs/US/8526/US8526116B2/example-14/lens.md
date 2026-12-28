# Zoom lens, 13 elements, 5.06 to 48.54 mm, f/3.98 to 7.2

- lens: US8526116B2/example-14
- source: US8526116B2
- example: Example 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 48.54
- f_number: 3.98 to 7.2
- half_field_deg: 38.92 to 4.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 13 elements and 10 aspheric surfaces. The focal length is
5.06 to 48.54 mm at f/3.98 to 7.2, with a half field of 38.92 to 4.55 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.98 | 38.92 | 0.37 | 13.62 | 10.93 | 3.73 | 1.55 |
| 2 | 14 | 4.49 | 15.49 | 6.58 | 7.42 | 5.59 | 5.66 | 4.96 |
| 3 | 48.54 | 7.2 | 4.55 | 13.49 | 0.51 | 0.48 | 9.86 | 5.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -132.623 | 0.5 | 1.91082 / 35.25 | element 1 |
| 2 | 18.296 | 1.47 | air |  |
| 3 | infinity | 13 | 2.001 / 29.14 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 43.27 | 2.21 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -22.037 | 0.2 | air | asphere |
| 7 | 14.958 | 1.75 | 1.55332 / 71.68 | element 3, asphere |
| 8 | 7727.761 | d8 | air | asphere |
| 9 | -145.984 | 0.41 | 1.85135 / 40.1 | element 4, asphere |
| 10 | 8.728 | 1.62 | air | asphere |
| 11 | -9.318 | 0.39 | 1.59282 / 68.63 | element 5 |
| 12 | 30.708 | 0.2 | air |  |
| 13 | 20.76 | 1.56 | 1.92286 / 20.88 | element 6 |
| 14 | -46.693 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.557 | 2.69 | 1.58313 / 59.38 | element 7, asphere |
| 17 | -26.447 | 0.2 | air | asphere |
| 18 | 9.627 | 2.44 | 1.59551 / 39.24 | element 8 |
| 19 | -8.768 | 0.4 | 1.91082 / 35.25 | element 9 |
| 20 | 4.168 | 2.13 | 1.497 / 81.54 | element 10 |
| 21 | -19.88 | d21 | air |  |
| 22 | 23.443 | 1.4 | 1.64769 / 33.79 | element 11 |
| 23 | -6.484 | 0.43 | 1.883 / 40.76 | element 12 |
| 24 | 6.015 | d24 | air |  |
| 25 | 22.243 | 2.43 | 1.53172 / 48.84 | element 13, asphere |
| 26 | -8.736 | 2.37 | air | asphere |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air |  |
| 29 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -4.55241E-05 | -2.3378E-08 | 1.48317E-08 |
| 6 | 0 | -1.68731E-04 | 1.416E-06 | 6.57008E-10 |
| 7 | 0 | 2.06812E-05 | 1.79092E-06 | -8.19542E-09 |
| 8 | 0 | 1.70175E-04 | -2.4146E-08 | 0 |
| 9 | 0 | -5.26699E-05 | -3.68749E-06 | 0 |
| 10 | 0 | 5.82584E-06 | -3.53034E-06 | 0 |
| 16 | 0 | -1.66951E-04 | -1.0454E-06 | -5.80901E-08 |
| 17 | 0 | 1.60669E-04 | -7.77575E-07 | 1.18726E-08 |
| 25 | 0 | 3.00054E-04 | 9.96891E-06 | -4.89032E-07 |
| 26 | 0 | 3.83113E-04 | 1.67824E-05 | -6.61553E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.92 deg, position 1 | 3.53 | mm | 0.0706 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 48.54 | mm | 0.194 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
