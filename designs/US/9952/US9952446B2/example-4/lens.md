# Zoom lens, 14 elements, 10.86 to 86.29 mm, f/1.85 to 2.47

- lens: US9952446B2/example-4
- source: US9952446B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.86 to 86.29
- f_number: 1.85 to 2.47
- half_field_deg: 15.44 to 1.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 10.86 to 86.29
mm at f/1.85 to 2.47, with a half field of 15.44 to 1.99 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 10.86 | 1.85 | 15.44 | 2 | 19.17 | 0.97 | 7.49 |
| 2 | 50.59 | 2.16 | 3.39 | 16.13 | 5.03 | 6.59 | 1.87 |
| 3 | 86.29 | 2.47 | 1.99 | 19.67 | 1.5 | 0.99 | 7.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.22 | 5.14 | 1.48749 / 70.2 | element 1 |
| 2 | -146.853 | 0.15 | air |  |
| 3 | 27.35 | 5.05 | 1.497 / 81.5 | element 2 |
| 4 | 92.976 | 3.27 | air |  |
| 5 | 36.906 | 3.42 | 1.48749 / 70.2 | element 3 |
| 6 | 704.212 | 1.2 | 2.00069 / 25.5 | element 4 |
| 7 | 48.594 | d7 | air |  |
| 8 | 42.924 | 0.7 | 1.91082 / 35.3 | element 5 |
| 9 | 9.395 | 4.31 | air |  |
| 10 | -10.577 | 0.7 | 1.6968 / 55.5 | element 6 |
| 11 | 15.311 | 1.49 | 1.95906 / 17.5 | element 7 |
| 12 | 935.148 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 11.81 | 3.76 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -41.581 | 1.15 | air | asphere |
| 16 | 10.9 | 2.78 | 1.48749 / 70.2 | element 9 |
| 17 | 312.999 | 0.8 | 2.00069 / 25.5 | element 10 |
| 18 | 8.584 | 0.72 | air |  |
| 19 | 14.327 | 2.2 | 1.6516 / 58.5 | element 11 |
| 20 | -30.277 | d20 | air |  |
| 21 | 24.627 | 1.45 | 1.94595 / 18 | element 12 |
| 22 | -43.875 | 0.6 | 2.001 / 29.1 | element 13 |
| 23 | 9.814 | d23 | air |  |
| 24 | 9.524 | 2.1 | 1.7725 / 49.6 | element 14 |
| 25 | 45.611 | 2.3 | air |  |
| 26 | infinity | 2.34 | 1.51633 / 64.1 |  |
| 27 | infinity | 3.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -1.13361 | 2.98325E-05 | 2.10785E-07 | 1.95005E-09 |
| 15 | 0 | 7.27073E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.86 | mm | 0.0434 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.07 | mm | 0.0283 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.44 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 50.59 | mm | 0.202 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.07 | mm | 0.0283 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.39 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 86.29 | mm | 0.345 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.07 | mm | 0.0431 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.99 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
