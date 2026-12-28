# Zoom lens, 9 elements, 4.59 to 17.63 mm, f/2.06 to 4.93

- lens: US9195032B2/example-9
- source: US9195032B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.59 to 17.63
- f_number: 2.06 to 4.93
- half_field_deg: 42.33 to 12.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus equipped with zoom lens
with bent optical path". It has 9 elements and 8 aspheric surfaces. The focal length is 4.59 to
17.63 mm at f/2.06 to 4.93, with a half field of 42.33 to 12.67 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.59 | 2.06 | 42.325 | 18.66 | 3.75 | 3 | 1.68 |
| 2 | 8.91 | 3.26 | 24.68 | 10.75 | 2.55 | 12.91 | 0.89 |
| 3 | 17.63 | 4.93 | 12.67 | 1.6 | 4.4 | 20.39 | 0.71 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.721 | 0.7 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 7.357 | 2.6 | air | asphere |
| 3 | infinity | 9.6 | 1.834 / 37.18 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 22.486 | 1.4 | 1.94595 / 17.94 | element 2 |
| 6 | 42.781 | d6 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 7.883 | 2.36 | 1.58313 / 59.38 | element 3, asphere |
| 9 | -62.774 | 0.2 | air | asphere |
| 10 | 8.552 | 1.36 | 1.51633 / 64.14 | element 4 |
| 11 | 10.233 | 0.6 | 1.84666 / 23.78 | element 5 |
| 12 | 5.693 | 0.99 | air |  |
| 13 | 18.839 | 0.6 | 1.64769 / 33.79 | element 6 |
| 14 | 7.921 | 1.84 | 1.58313 / 59.38 | element 7 |
| 15 | -19.618 | d15 | air |  |
| 16 | 64.854 | 0.6 | 1.58313 / 59.38 | element 8, asphere |
| 17 | 8.067 | d17 | air | asphere |
| 18 | 27.277 | 2.52 | 1.53071 / 55.69 | element 9, asphere |
| 19 | -7.888 | d19 | air | asphere |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.4 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.93489E-05 | -1.29158E-07 | -1.16334E-08 | 1.41556E-10 |
| 2 | -0.473 | -1.8245E-04 | 1.42535E-06 | -8.24347E-08 | 8.35344E-10 |
| 8 | -0.198 | -1.03246E-04 | 3.49289E-07 | 6.10872E-09 | 0 |
| 9 | 0 | 1.80453E-04 | 1.17049E-07 | 7.5942E-09 | 0 |
| 16 | 0 | 7.72531E-04 | -3.8726E-05 | 8.88557E-07 | 0 |
| 17 | 0 | 8.16286E-04 | -4.32734E-05 | 1.88065E-06 | -9.19886E-08 |
| 18 | 0 | -5.96735E-04 | 1.42792E-05 | -8.01527E-07 | 0 |
| 19 | 0 | 8.74596E-04 | -9.08054E-06 | -5.08363E-07 | 4.13678E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.59 | mm | 0.0184 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.16 | mm | 0.0126 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.325 deg, position 1 | 3.62 | mm | 0.0724 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 8.91 | mm | 0.0356 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.35 | mm | 0.0094 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.68 deg, position 2 | 4.16 | mm | 0.0832 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 17.63 | mm | 0.0705 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.19 | mm | 0.00881 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.67 deg, position 3 | 4.16 | mm | 0.0832 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_2` (calculated 2.32489), `bf_3` (calculated 2.1506): printed BF does not
  follow exactly from the 2-decimal table spaces (paraxial focus differs by 0.01-0.05).
