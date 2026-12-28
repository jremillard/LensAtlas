# Zoom lens, 13 elements, 9.06 to 42.5 mm, f/1.85 to 2.88

- lens: US10761305B2/data-3
- source: US10761305B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 42.5
- f_number: 1.85 to 2.88
- half_field_deg: 35.52 to 10.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 9.06 to 42.5 mm at f/1.85 to 2.88, with a
half field of 35.52 to 10.52 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d12 | d17 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 1.85 | 35.52 | 0.29 | 12.41 | 5.57 | 5.49 | 0.89 | 0.96 | 4.3 | 3.05 |
| 2 | 15.52 | 2.5 | 26.25 | -0.11 | 5.76 | 3.38 | 3.61 | 0.4 | 1.41 | 9.14 | 6.06 |
| 3 | 42.5 | 2.88 | 10.52 | 16.51 | 0.69 | 1.19 | 2.85 | 1.83 | 2.76 | 11.78 | 7.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.988 | 0.8 | 1.94595 / 18 | element 1 |
| 2 | 22.821 | 3.51 | 1.8042 / 46.5 | element 2 |
| 3 | 129.055 | d3 | air |  |
| 4 | 66.53 | 0.7 | 1.88202 / 37.2 | element 3 |
| 5 | 10.469 | 4.54 | air | asphere |
| 6 | -45.781 | 0.4 | 1.88202 / 37.2 | element 4 |
| 7 | 43.487 | 0.1 | air |  |
| 8 | 25.818 | 1.74 | 1.95906 / 17.5 | element 5 |
| 9 | -78.185 | 1.02 | air |  |
| 10 | -17.234 | 0.4 | 1.7725 / 49.6 | element 6 |
| 11 | -80.35 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 13.672 | 3.83 | 1.78086 / 48.3 | element 7, asphere |
| 14 | -34.303 | 0.1 | air | asphere |
| 15 | 12.002 | 3.46 | 1.49695 / 81.6 | element 8 |
| 16 | -124.118 | 0.4 | 1.85478 / 24.8 | element 9 |
| 17 | 9.243 | d17 | air |  |
| 18 | 33.948 | 2.07 | 1.497 / 81.5 | element 10 |
| 19 | -26.472 | d19 | air |  |
| 20 | 14.272 | 2.89 | 1.63694 / 35.9 | element 11 |
| 21 | -33.629 | d21 | air |  |
| 22 | -20.39 | 0.4 | 1.88236 / 37.2 | element 12 |
| 23 | 15.357 | d23 | air |  |
| 24 | 25.056 | 2.2 | 1.85135 / 40.1 | element 13, asphere |
| 25 | 290.032 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 3.67272E-06 | 3.21767E-07 | -6.27558E-09 | 1.44654E-10 |
| 13 | 0 | -5.64138E-05 | -1.36603E-07 | 0 | 0 |
| 14 | 0 | 3.91437E-05 | -1.55738E-07 | 7.92017E-10 | 2.40964E-12 |
| 24 | 0 | -7.53019E-06 | 2.38999E-07 | -6.38981E-10 | 1.07827E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.05 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.52 deg, position 1 | 6.47 | mm | 0.129 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.52 | mm | 0.0621 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.06 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.25 deg, position 2 | 7.65 | mm | 0.153 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 42.5 | mm | 0.17 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.33 | mm | 0.0293 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.52 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.59769), `ih_2` (calculated 7.23421), `ih_3` (calculated
  8.04901): the printed height is that without distortion.
