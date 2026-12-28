# Zoom lens, 15 elements, 20.61 to 67.93 mm, f/4.12

- lens: US12574644B2/example-10
- source: US12574644B2
- example: Example 10, TABLE-US-00046 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 67.93
- f_number: 4.12
- half_field_deg: 43.88 to 17.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 8 aspheric surfaces. The focal length is 20.61 to 67.93 mm at f/4.12, with a half field
of 43.88 to 17.66 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d20 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.61 | 4.12 | 43.875 | 0.8 | 20.21 | 4.02 | 2.29 | 9.68 | 15.51 |
| 2 | 35.93 | 4.12 | 31.045 | 14.71 | 8.56 | 3.54 | 3.14 | 9.31 | 25.53 |
| 3 | 67.93 | 4.12 | 17.655 | 35.35 | 2 | 1.2 | 2.3 | 12.5 | 39.17 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.067 | 1.7 | 1.86966 / 20 | element 1 |
| 2 | 57.117 | 7 | 1.72916 / 54.7 | element 2 |
| 3 | 380.913 | d3 | air |  |
| 4 | 67.046 | 1.3 | 1.95375 / 32.3 | element 3 |
| 5 | 14.241 | 8.09 | air |  |
| 6 | -40.993 | 1 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 91.614 | 0.33 | air | asphere |
| 8 | 37.96 | 4.52 | 1.85451 / 25.2 | element 5 |
| 9 | -42.27 | 1.21 | air |  |
| 10 | -23.829 | 1 | 1.497 / 81.6 | element 6 |
| 11 | -111.397 | d11 | air |  |
| 12 | infinity | 3.64 | air | stop |
| 13 | 23.381 | 6.7 | 1.63858 / 55.2 | element 7, asphere |
| 14 | -33.091 | 0.2 | air | asphere |
| 15 | -273.257 | 6.48 | 1.497 / 81.6 | element 8 |
| 16 | -15.516 | 1 | 1.95375 / 32.3 | element 9 |
| 17 | -20.78 | 0.2 | air |  |
| 18 | -30.314 | 1 | 1.8061 / 40.7 | element 10 |
| 19 | 20.81 | 3.23 | 1.497 / 81.6 | element 11 |
| 20 | 81.327 | d20 | air |  |
| 21 | 27.102 | 6.27 | 1.4971 / 81.6 | element 12, asphere |
| 22 | -19.31 | d22 | air | asphere |
| 23 | -65.562 | 2.35 | 1.64769 / 33.8 | element 13 |
| 24 | -32.528 | 0.51 | air |  |
| 25 | -56.954 | 1.8 | 1.76802 / 49.2 | element 14, asphere |
| 26 | 45.51 | d26 | air | asphere |
| 27 | -22.834 | 1 | 1.59349 / 67 | element 15 |
| 28 | -48.914 | d28 | air |  |
| 29 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 6.25668E-06 | -9.62733E-08 | 3.43699E-10 | 0 |
| 7 | 0 | 1.11747E-07 | -9.51503E-08 | 3.08546E-10 | 0 |
| 13 | 0 | -1.20206E-05 | -6.78434E-09 | 5.05074E-11 | 0 |
| 14 | 0 | 1.68789E-05 | -1.29804E-08 | 2.00819E-10 | -3.66149E-13 |
| 21 | 0 | -1.61288E-05 | -4.50657E-08 | 2.85993E-11 | 0 |
| 22 | 0 | 3.40694E-05 | -5.33512E-08 | 9.10212E-12 | 0 |
| 25 | 0 | 1.73831E-05 | -8.90958E-08 | -1.9876E-10 | 0 |
| 26 | 0 | 2.15253E-05 | -1.4272E-08 | -3.6906E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | TABLE-US-00046 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.875 deg, position 1 | 19.82 | mm | 0.396 | printed | TABLE-US-00046 or the text next to it |
| f_2 | focal length | position 2 | 35.93 | mm | 0.144 | printed | TABLE-US-00046 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.045 deg, position 2 | 21.63 | mm | 0.433 | printed | TABLE-US-00046 or the text next to it |
| f_3 | focal length | position 3 | 67.93 | mm | 0.272 | printed | TABLE-US-00046 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.655 deg, position 3 | 21.62 | mm | 0.432 | printed | TABLE-US-00046 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful values** `ih_1` (calculated 17.2652), `ih_2` (calculated 22.0967), `ih_3` (calculated
  22.8137): the printed height is that without distortion.
