# Zoom lens, 15 elements, 20.61 to 67.9 mm, f/4.12

- lens: US12574644B2/example-12
- source: US12574644B2
- example: Example 12, TABLE-US-00056 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 67.9
- f_number: 4.12
- half_field_deg: 43.84 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 8 aspheric surfaces. The focal length is 20.61 to 67.9 mm at f/4.12, with a half field
of 43.84 to 17.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.61 | 4.12 | 43.845 | 0.8 | 20 | 5.59 | 3.37 | 10.37 | 17.32 |
| 2 | 36.05 | 4.12 | 30.94 | 14.14 | 9.32 | 2.59 | 2.41 | 14.33 | 26.95 |
| 3 | 67.9 | 4.12 | 17.65 | 33.84 | 2 | 1 | 2.3 | 16.03 | 42.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.664 | 1.7 | 1.94595 / 18 | element 1 |
| 2 | 57.456 | 7.2 | 1.64 / 60.2 | element 2 |
| 3 | 640.516 | d3 | air |  |
| 4 | 157.642 | 1.3 | 1.7725 / 49.6 | element 3 |
| 5 | 14.219 | 8.49 | air |  |
| 6 | -50.958 | 1.04 | 1.76802 / 49.2 | element 4, asphere |
| 7 | -500 | 0.2 | air | asphere |
| 8 | 113.244 | 3.15 | 1.85478 / 24.8 | element 5 |
| 9 | -48.972 | 1.56 | air |  |
| 10 | -23.517 | 1 | 1.497 / 81.6 | element 6 |
| 11 | -71.945 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 33.936 | 3.23 | 1.76802 / 49.2 | element 7, asphere |
| 14 | 58.291 | 0.2 | air | asphere |
| 15 | 16.65 | 1 | 1.8707 / 40.7 | element 8 |
| 16 | 12.223 | 5.92 | 1.48749 / 70.4 | element 9 |
| 17 | 33.788 | d17 | air |  |
| 18 | 27.133 | 4.57 | 1.497 / 81.6 | element 10 |
| 19 | -46.112 | 1 | 1.8061 / 33.3 | element 11 |
| 20 | 59.459 | 3.03 | air |  |
| 21 | 27.462 | 6.2 | 1.4971 / 81.6 | element 12, asphere |
| 22 | -19.811 | d22 | air | asphere |
| 23 | -81.14 | 3.1 | 1.85478 / 24.8 | element 13 |
| 24 | -32.992 | 0.2 | air |  |
| 25 | -40.386 | 1 | 1.76802 / 49.2 | element 14, asphere |
| 26 | 53.043 | d26 | air | asphere |
| 27 | -25.104 | 1 | 1.84666 / 23.8 | element 15 |
| 28 | -33.333 | d28 | air |  |
| 29 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.38159E-06 | -2.19323E-07 | 9.07387E-10 | -3.96897E-12 |
| 7 | 0 | -9.3436E-06 | -2.31682E-07 | 6.57539E-10 | -2.83771E-12 |
| 13 | 0 | 2.31312E-05 | 1.39769E-07 | -3.7323E-10 | 1.77318E-12 |
| 14 | 0 | 3.1353E-05 | 1.74534E-07 | -3.77148E-10 | 2.30157E-12 |
| 21 | 0 | -3.47161E-05 | 1.97142E-08 | -5.57216E-10 | -5.10292E-13 |
| 22 | 0 | 3.30726E-05 | -5.12963E-08 | -8.95613E-11 | -2.12878E-12 |
| 25 | 0 | 1.76298E-05 | -1.3847E-07 | 4.27292E-10 | -1.18477E-12 |
| 26 | 0 | 1.90553E-05 | -9.73622E-08 | 5.63201E-10 | -2.55699E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | TABLE-US-00056 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.845 deg, position 1 | 19.79 | mm | 0.396 | printed | TABLE-US-00056 or the text next to it |
| f_2 | focal length | position 2 | 36.05 | mm | 0.144 | printed | TABLE-US-00056 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.94 deg, position 2 | 21.61 | mm | 0.432 | printed | TABLE-US-00056 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00056 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.65 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00056 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful values** `ih_1` (calculated 17.2998), `ih_3` (calculated 22.6166): the printed height
  is that without distortion.
