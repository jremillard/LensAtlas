# Zoom lens, 9 elements, 18.53 to 53.93 mm, f/3.51 to 5.88

- lens: US8854504B2/example-5
- source: US8854504B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.53 to 53.93
- f_number: 3.51 to 5.88
- half_field_deg: 36.4 to 14.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 18.53 to 53.93 mm at
f/3.51 to 5.88, with a half field of 36.4 to 14.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 18.53 | 3.51 | 36.4 | 24.2 | 4.39 | 11.21 | 18.5 |
| 2 | 31.27 | 4.3 | 23.6 | 9.36 | 9.23 | 6.37 | 28.71 |
| 3 | 53.93 | 5.88 | 14.21 | 1.2 | 13.85 | 1.75 | 47.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.644 | 1.3 | 1.7859 / 44.2 | element 1 |
| 2 | 14.52 | 6.52 | air |  |
| 3 | -61.168 | 1.1 | 1.7725 / 49.6 | element 2 |
| 4 | 48.244 | 0.25 | air |  |
| 5 | 26.532 | 2.09 | 1.94595 / 18 | element 3 |
| 6 | 56.907 | d6 | air |  |
| 7 | 30.119 | 1.77 | 1.58313 / 59.4 | element 4, asphere |
| 8 | -387.552 | 5.46 | air |  |
| 9 | 25.521 | 0.8 | 1.84666 / 23.9 | element 5 |
| 10 | 12.932 | 3.63 | 1.6968 / 55.5 | element 6 |
| 11 | -102.805 | 2 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 230.938 | 1.8 | 1.55332 / 71.7 | element 7 |
| 14 | 25.036 | d14 | air | asphere |
| 15 | 105.356 | 1.2 | 1.58306 / 30.2 | element 8 |
| 16 | 65.266 | 0.91 | air | asphere |
| 17 | 20.759 | 2.89 | 1.6393 / 44.9 | element 9 |
| 18 | 44.624 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.03462E-05 | -9.15278E-09 | 5.32403E-11 | 0 |
| 14 | 0 | -1.84903E-05 | 5.43932E-07 | -7.69363E-09 | 0 |
| 16 | 0 | 5.18742E-05 | -5.01621E-08 | 1.91723E-09 | -6.36803E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.53 | mm | 0.0741 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.4 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 31.27 | mm | 0.125 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.71 | mm | 0.115 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.6 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 53.93 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.68 | mm | 0.191 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.21 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.4554), `ih_2` (calculated 13.3341): the printed height
  is that without distortion.
