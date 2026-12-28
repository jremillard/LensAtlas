# Zoom lens, 13 elements, 4.42 to 210 mm, f/2.69 to 6.35

- lens: US9470904B2/example-3
- source: US9470904B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.42 to 210
- f_number: 2.69 to 6.35
- half_field_deg: 41.56 to 1.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 4.42 to 210 mm
at f/2.69 to 6.35, with a half field of 41.56 to 1.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.42 | 2.69 | 41.56 | 0.78 | 36.08 | 9.8 | 2.73 | 4.72 | 10.01 |
| 2 | 14.23 | 3.82 | 15.3 | 16.6 | 13.5 | 3.45 | 5.61 | 4.82 | 18.55 |
| 3 | 210 | 6.35 | 1.04 | 61.74 | 1.05 | 0.35 | 8.77 | 25.3 | 8.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.789 | 1.45 | 1.91082 / 35.3 | element 1 |
| 2 | 49.843 | 5.51 | 1.497 / 81.5 | element 2 |
| 3 | -191.211 | 0.1 | air |  |
| 4 | 41.143 | 3.3 | 1.497 / 81.5 | element 3 |
| 5 | 123.785 | d5 | air |  |
| 6 | 190.357 | 0.75 | 1.83481 / 42.7 | element 4 |
| 7 | 8.502 | 5.19 | air |  |
| 8 | -31.911 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 31.911 | 0.15 | air |  |
| 10 | 17.269 | 1.97 | 1.95906 / 17.5 | element 6 |
| 11 | 59.201 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.08 | 2.7 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -154.777 | 2.06 | air | asphere |
| 15 | 28.619 | 0.6 | 1.804 / 46.6 | element 8 |
| 16 | 10.52 | 0.35 | air |  |
| 17 | 15.233 | 0.6 | 2.001 / 29.1 | element 9 |
| 18 | 10.938 | 2.43 | 1.497 / 81.5 | element 10 |
| 19 | -25.67 | d19 | air |  |
| 20 | 116.246 | 0.7 | 1.48749 / 70.2 | element 11 |
| 21 | 24.656 | d21 | air |  |
| 22 | 25.059 | 2.2 | 1.883 / 40.8 | element 12 |
| 23 | -25.059 | 0.5 | 2.00069 / 25.5 | element 13 |
| 24 | -2889.001 | d24 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.0076261 | -9.09797E-05 | -3.52936E-07 | -4.79796E-09 |
| 14 | 0 | 2.33477E-05 | -4.82626E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.54 | mm | 0.0462 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.56 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 14.23 | mm | 0.0569 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.07 | mm | 0.0803 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.3 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 210 | mm | 0.84 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.98 | mm | 0.105 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.04 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
