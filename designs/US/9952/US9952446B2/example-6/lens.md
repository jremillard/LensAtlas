# Zoom lens, 15 elements, 17.66 to 135.81 mm, f/1.85 to 3.91

- lens: US9952446B2/example-6
- source: US9952446B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.66 to 135.81
- f_number: 1.85 to 3.91
- half_field_deg: 9.64 to 1.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 17.66 to 135.81
mm at f/1.85 to 3.91, with a half field of 9.64 to 1.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d22 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 17.66 | 1.85 | 9.64 | 1.4 | 18.8 | 3.28 | 5.37 |
| 2 | 54.67 | 2.83 | 3.14 | 12.83 | 7.37 | 7.03 | 1.62 |
| 3 | 135.81 | 3.91 | 1.27 | 18.72 | 1.49 | 1 | 7.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 251.23 | 2.3 | 1.48749 / 70.2 | element 1 |
| 2 | -174.561 | 0.15 | air |  |
| 3 | 27.272 | 5.98 | 1.497 / 81.5 | element 2 |
| 4 | 112.64 | 0.15 | air |  |
| 5 | 25.695 | 4.52 | 1.497 / 81.5 | element 3 |
| 6 | 71.7 | 4.44 | air |  |
| 7 | 19.249 | 4.72 | 1.48749 / 70.2 | element 4 |
| 8 | -376.639 | 1 | 1.91082 / 35.3 | element 5 |
| 9 | 14.245 | d9 | air |  |
| 10 | 28.804 | 0.6 | 2.001 / 29.1 | element 6 |
| 11 | 9.048 | 3.29 | air |  |
| 12 | -9.356 | 0.5 | 1.6968 / 55.5 | element 7 |
| 13 | 16.344 | 1.19 | 1.95906 / 17.5 | element 8 |
| 14 | -96.366 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | 11.416 | 4.61 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -28.7 | 1.12 | air | asphere |
| 18 | 18.972 | 0.6 | 2.00069 / 25.5 | element 10 |
| 19 | 8.356 | 3.68 | 1.48749 / 70.2 | element 11 |
| 20 | 74.522 | 0.69 | air |  |
| 21 | 33.681 | 2.2 | 1.48749 / 70.2 | element 12 |
| 22 | -23.227 | d22 | air |  |
| 23 | 49.591 | 1.71 | 1.95906 / 17.5 | element 13 |
| 24 | -15.398 | 0.5 | 2.001 / 29.1 | element 14 |
| 25 | 11.205 | d25 | air |  |
| 26 | 12.011 | 1.76 | 1.60342 / 38 | element 15 |
| 27 | -169.396 | 2 | air |  |
| 28 | infinity | 2.34 | 1.51633 / 64.1 |  |
| 29 | infinity | 3.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.419849 | -5.61616E-05 | 2.28336E-07 | 7.2549E-11 |
| 17 | -3.98168 | 6.97491E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.66 | mm | 0.0706 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.84 | mm | 0.0274 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 9.64 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 54.67 | mm | 0.219 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.84 | mm | 0.0274 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.14 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 135.81 | mm | 0.543 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.84 | mm | 0.0679 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.27 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
