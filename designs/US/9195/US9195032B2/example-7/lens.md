# Zoom lens, 8 elements, 4.93 to 19.26 mm, f/2.04 to 4.88

- lens: US9195032B2/example-7
- source: US9195032B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.93 to 19.26
- f_number: 2.04 to 4.88
- half_field_deg: 40.66 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus equipped with zoom lens
with bent optical path". It has 8 elements and 6 aspheric surfaces. The focal length is 4.93 to
19.26 mm at f/2.04 to 4.88, with a half field of 40.66 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.93 | 2.04 | 40.655 | 17.91 | 3.51 | 2.1 | 2.06 |
| 2 | 9.58 | 3.28 | 23.39 | 10.36 | 1.12 | 13.25 | 0.82 |
| 3 | 19.26 | 4.88 | 11.9 | 1.1 | 3.07 | 20.89 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.195 | 0.71 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 6.532 | 2.26 | air | asphere |
| 3 | infinity | 9.4 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 19.618 | 1.58 | 1.92286 / 20.88 | element 2 |
| 6 | 40.454 | d6 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.1 | 3.7 | 1.497 / 81.61 | element 3, asphere |
| 9 | -19.738 | 0.2 | air | asphere |
| 10 | 11.344 | 2.42 | 1.51633 / 64.14 | element 4 |
| 11 | -26.489 | 0.7 | 1.883 / 40.76 | element 5 |
| 12 | 5.901 | 0.58 | air |  |
| 13 | 7.786 | 2.02 | 1.497 / 81.61 | element 6 |
| 14 | -15.169 | d14 | air |  |
| 15 | 25.467 | 1.3 | 1.51633 / 64.14 | element 7 |
| 16 | 7.121 | d16 | air |  |
| 17 | -328.706 | 1.53 | 1.7432 / 49.34 | element 8 |
| 18 | -12.674 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.4 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.21889E-04 | 9.77481E-06 | -2.27194E-07 | 2.41713E-09 |
| 2 | 0 | -9.39369E-04 | 4.83003E-06 | -3.13895E-07 | 0 |
| 6 | 0 | 1.51335E-05 | 3.40697E-07 | 0 | 0 |
| 8 | 0 | -2.25534E-04 | -2.31764E-06 | -2.31822E-08 | 0 |
| 9 | 0 | 2.79817E-04 | -2.89422E-06 | 8.12041E-08 | 0 |
| 18 | 0 | 9.93323E-04 | -2.81941E-05 | 2.53008E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.93 | mm | 0.0197 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.37 | mm | 0.0135 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.655 deg, position 1 | 3.67 | mm | 0.0734 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.58 | mm | 0.0383 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.08 | mm | 0.00832 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.39 deg, position 2 | 4.16 | mm | 0.0832 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 19.26 | mm | 0.077 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.79 | mm | 0.00963 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.9 deg, position 3 | 4.16 | mm | 0.0832 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_2` (calculated 2.05804), `bf_3` (calculated 1.75287): printed BF does not
  follow exactly from the 2-decimal table spaces (paraxial focus differs by 0.01-0.05).
