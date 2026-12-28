# Zoom lens, 14 elements, 4.3 to 208 mm, f/2.87 to 7.07

- lens: US9069156B2/example-3
- source: US9069156B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 208
- f_number: 2.87 to 7.07
- half_field_deg: 37.77 to 1.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 14 elements and 4 aspheric surfaces. The focal length is 4.3 to 208 mm at f/2.87
to 7.07, with a half field of 37.77 to 1.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.3 | 2.87 | 37.77 | 0.78 | 34.33 | 10.02 | 2.9 | 4.17 | 9 |
| 2 | 12.77 | 5 | 16.88 | 16.61 | 13.65 | 3.67 | 4.34 | 5.36 | 17.62 |
| 3 | 208 | 7.07 | 1.07 | 62.85 | 0.87 | -0.5 | 8.82 | 25.96 | 8.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.858 | 1 | 1.834 / 37.2 | element 1 |
| 2 | 51.351 | 5.7 | 1.43875 / 94.9 | element 2 |
| 3 | -146.23 | 0.18 | air |  |
| 4 | 44.371 | 3.6 | 1.59282 / 68.6 | element 3 |
| 5 | 178.856 | d5 | air |  |
| 6 | 284.299 | 0.7 | 1.883 / 40.8 | element 4, asphere |
| 7 | 8.452 | 4.64 | air | asphere |
| 8 | -34.894 | 0.5 | 1.804 / 46.6 | element 5 |
| 9 | 28.442 | 0.2 | air |  |
| 10 | 16.926 | 2 | 1.94595 / 18 | element 6 |
| 11 | 87.126 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.061 | 3.65 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -71.895 | 2.07 | air | asphere |
| 15 | 33.298 | 0.5 | 1.64769 / 33.8 | element 8 |
| 16 | 10.865 | 0.18 | air |  |
| 17 | 12.867 | 0.5 | 1.804 / 46.6 | element 9 |
| 18 | 8.112 | 2.55 | 1.43875 / 94.9 | element 10 |
| 19 | -26.71 | 0.3 | air |  |
| 20 | -32.714 | 0.5 | 1.43875 / 94.9 | element 11 |
| 21 | 33.396 | d21 | air |  |
| 22 | 69.528 | 1.5 | 1.48749 / 70.2 | element 12 |
| 23 | -83.853 | d23 | air |  |
| 24 | 24.716 | 2.5 | 1.7495 / 35.3 | element 13 |
| 25 | -36.247 | 0.5 | 1.94595 / 18 | element 14 |
| 26 | -7074.464 | d26 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -16653.7 | 1.59155E-05 | 3.94905E-07 | -1.02328E-08 | 4.49998E-11 | 9.41671E-14 |
| 7 | 0.0511487 | -8.45566E-05 | 3.16949E-06 | -3.44729E-08 | -6.31977E-10 | 1.78549E-12 |
| 13 | 0.0142419 | -1.23913E-05 | -2.77736E-07 | 1.13051E-08 | 2.62605E-10 | 0 |
| 14 | 97.6358 | 1.67979E-04 | 1.19681E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.83 | mm | 0.0393 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.77 | mm | 0.0511 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.45 | mm | 0.0738 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 208 | mm | 0.832 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.07 | mm | 0.104 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
