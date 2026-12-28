# Zoom lens, 14 elements, 10.21 to 21.3 mm, f/4 to 5.42

- lens: US8970967B2/example-4
- source: US8970967B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.21 to 21.3
- f_number: 4 to 5.42
- half_field_deg: 53.23 to 32.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image-pickup apparatus having the
same, and image projection apparatus having the same". It has 14 elements and 3 aspheric surfaces.
The focal length is 10.21 to 21.3 mm at f/4 to 5.42, with a half field of 53.23 to 32.67 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d13 | d17 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.21 | 4 | 53.23 | 14.57 | 23.63 | 1.24 | 11.45 | 34.8 |
| 2 | 15.66 | 4.72 | 41.1 | 14.94 | 8.92 | 6.94 | 5.75 | 43.11 |
| 3 | 21.3 | 5.42 | 32.67 | 12.41 | 3.34 | 10.97 | 1.71 | 51.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -559.121 | 3.5 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 18.959 | d2 | air |  |
| 3 | -130.418 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 21.266 | 0.1 | 1.67271 / 16.7 | element 3 |
| 5 | 16.383 | 2.72 | air | asphere |
| 6 | 21.165 | 5.22 | 1.84666 / 23.8 | element 4 |
| 7 | 71.531 | d7 | air |  |
| 8 | 66.634 | 1.25 | 1.83481 / 42.7 | element 5 |
| 9 | 14.299 | 3.4 | 1.51742 / 52.4 | element 6 |
| 10 | -274.364 | 1.54 | air |  |
| 11 | infinity | 1.1 | air | stop |
| 12 | 30.151 | 1.79 | 1.51823 / 58.9 | element 7 |
| 13 | -34.255 | d13 | air |  |
| 14 | -31.622 | 0.8 | 1.804 / 46.6 | element 8 |
| 15 | 42.866 | 0.94 | air |  |
| 16 | 35.291 | 2.54 | 1.84666 / 23.8 | element 9 |
| 17 | -175.418 | d17 | air |  |
| 18 | 21.047 | 5.58 | 1.497 / 81.5 | element 10 |
| 19 | -62.672 | 1 | 1.834 / 37.2 | element 11 |
| 20 | 37.505 | 0.1 | air |  |
| 21 | 32.789 | 4.25 | 1.43875 / 94.9 | element 12 |
| 22 | -41.607 | 0.15 | air |  |
| 23 | 48.224 | 1 | 1.834 / 37.2 | element 13 |
| 24 | 15.535 | 7.16 | 1.48749 / 70.2 | element 14 |
| 25 | -33.616 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.59761E-05 | -5.07871E-08 | 8.0074E-11 | -6.98422E-14 | 2.71642E-17 |
| 5 | 0 | 1.04678E-05 | -1.8051E-07 | 3.73075E-10 | 1.0691E-12 | -1.17062E-14 |
| 25 | 0 | 2.53754E-05 | 1.08679E-07 | -2.9483E-10 | 2.78323E-12 | 5.57681E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.21 | mm | 0.0408 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.8 | mm | 0.139 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 53.23 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.66 | mm | 0.0626 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.11 | mm | 0.172 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 41.1 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 21.3 | mm | 0.0852 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.43 | mm | 0.206 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.67 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 13.3457): the printed height is that without distortion.
