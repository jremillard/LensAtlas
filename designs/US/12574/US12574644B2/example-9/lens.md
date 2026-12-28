# Zoom lens, 12 elements, 20.61 to 67.92 mm, f/4.12

- lens: US12574644B2/example-9
- source: US12574644B2
- example: Example 9, TABLE-US-00041 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 67.92
- f_number: 4.12
- half_field_deg: 43.93 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 8 aspheric surfaces. The focal length is 20.61 to 67.92 mm at f/4.12, with a half field
of 43.93 to 17.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.61 | 4.12 | 43.93 | 0.8 | 21.74 | 5.84 | 6.18 | 23.22 |
| 2 | 36.06 | 4.12 | 30.95 | 15.33 | 9.47 | 4.22 | 4.92 | 36.01 |
| 3 | 67.92 | 4.12 | 17.65 | 31.36 | 2 | 1.71 | 2.5 | 60.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.623 | 1.7 | 1.86966 / 20 | element 1 |
| 2 | 54.681 | 7 | 1.72916 / 54.7 | element 2 |
| 3 | 332.373 | d3 | air |  |
| 4 | 112.822 | 1.3 | 1.76385 / 48.5 | element 3 |
| 5 | 14.111 | 8.51 | air |  |
| 6 | -57.867 | 1 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 46.635 | 0.2 | air | asphere |
| 8 | 31.025 | 6.12 | 1.77047 / 29.7 | element 5 |
| 9 | -48.121 | 1.32 | air |  |
| 10 | -24.359 | 1 | 1.497 / 81.6 | element 6 |
| 11 | -48.664 | d11 | air |  |
| 12 | infinity | 1.55 | air | stop |
| 13 | 26.696 | 7.98 | 1.58313 / 59.5 | element 7, asphere |
| 14 | -28.778 | 0.2 | air | asphere |
| 15 | -73.914 | 5.89 | 1.497 / 81.6 | element 8 |
| 16 | -13.975 | 1 | 1.7495 / 35.3 | element 9 |
| 17 | 471.087 | d17 | air |  |
| 18 | 46.673 | 5.77 | 1.4971 / 81.6 | element 10, asphere |
| 19 | -17.742 | d19 | air | asphere |
| 20 | -49.406 | 2.02 | 1.84666 / 23.8 | element 11 |
| 21 | -29.74 | 0.96 | air |  |
| 22 | -48.807 | 2.34 | 1.76802 / 49.2 | element 12, asphere |
| 23 | 33.29 | d23 | air | asphere |
| 24 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.75046E-06 | -1.54524E-08 | 3.07598E-11 | 0 |
| 7 | 0 | -4.09005E-06 | -2.24898E-08 | -4.87715E-11 | 0 |
| 13 | 0 | -7.4192E-07 | 3.73579E-09 | 4.74642E-11 | 0 |
| 14 | 0 | 1.67881E-05 | -5.31183E-08 | 3.80372E-10 | -1.7411E-12 |
| 18 | 0 | -5.70619E-06 | -4.64821E-08 | 0 | 0 |
| 19 | 0 | 4.47491E-05 | -7.21873E-08 | 1.89339E-10 | 0 |
| 22 | 0 | -3.84662E-06 | -9.73329E-08 | 9.91278E-11 | 0 |
| 23 | 0 | -4.68484E-06 | -9.19649E-09 | -7.46306E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | TABLE-US-00041 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.93 deg, position 1 | 19.86 | mm | 0.397 | printed | TABLE-US-00041 or the text next to it |
| f_2 | focal length | position 2 | 36.06 | mm | 0.144 | printed | TABLE-US-00041 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.95 deg, position 2 | 21.62 | mm | 0.432 | printed | TABLE-US-00041 or the text next to it |
| f_3 | focal length | position 3 | 67.92 | mm | 0.272 | printed | TABLE-US-00041 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.65 deg, position 3 | 21.61 | mm | 0.432 | printed | TABLE-US-00041 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful values** `ih_1` (calculated 17.3384), `ih_2` (calculated 22.3757), `ih_3` (calculated
  22.5518): the printed height is that without distortion.
