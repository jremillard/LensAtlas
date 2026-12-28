# Zoom lens, 13 elements, 12.35 to 49.4 mm, f/1.75 to 4.3

- lens: US11061203B2/example-10
- source: US11061203B2
- example: Numerical Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.35 to 49.4
- f_number: 1.75 to 4.3
- half_field_deg: 41.04 to 12.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus and
image pickup system including the zoom lens". It has 13 elements and 2 aspheric surfaces. The focal
length is 12.35 to 49.4 mm at f/1.75 to 4.3, with a half field of 41.04 to 12.28 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 12.35 | 1.75 | 41.04 | 46.26 | 1.35 | 1.65 | 11.69 |
| 2 | 24.76 | 2.8 | 23.47 | 24.36 | 13.28 | 20.45 | 2.87 |
| 3 | 49.4 | 4.3 | 12.28 | 2.46 | 35.5 | 20.12 | 2.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.795 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 21.425 | 12.04 | air |  |
| 3 | -48.088 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 149.952 | 0.7 | air |  |
| 5 | 58.187 | 4.98 | 1.89286 / 20.4 | element 3 |
| 6 | 259.762 | d6 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | 40.966 | 6.23 | 1.58313 / 59.4 | element 4, asphere |
| 9 | -97.306 | 4 | air | asphere |
| 10 | 30.041 | 4.73 | 1.497 / 81.5 | element 5 |
| 11 | -64.147 | 1.4 | air |  |
| 12 | 117.409 | 0.9 | 1.90366 / 31.3 | element 6 |
| 13 | 22.675 | 1.65 | air |  |
| 14 | 49.824 | 3 | 1.497 / 81.5 | element 7 |
| 15 | -40.815 | d15 | air |  |
| 16 | -38.456 | 0.8 | 1.497 / 81.5 | element 8 |
| 17 | 44.379 | 1.88 | 1.68893 / 31.1 | element 9 |
| 18 | 80.193 | d18 | air |  |
| 19 | 29.709 | 6.08 | 1.83481 / 42.7 | element 10 |
| 20 | -101.5 | 1.2 | 1.68893 / 31.1 | element 11 |
| 21 | 20.465 | 1.34 | air |  |
| 22 | 27.558 | 4.62 | 1.497 / 81.5 | element 12 |
| 23 | -44.485 | d23 | air |  |
| 24 | -25.132 | 1 | 1.497 / 81.5 | element 13 |
| 25 | -67.081 | 1.5 | air |  |
| 26 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 27 | infinity | 4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.47811E-05 | -5.544E-08 | 7.77209E-11 | -7.02865E-13 | -1.67398E-15 |
| 9 | 0 | -3.42729E-06 | -5.24578E-08 | 1.20213E-10 | -9.58136E-13 | -6.66911E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.35 | mm | 0.0494 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.29 | mm | 0.0252 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.04 deg, position 1 | 10.75 | mm | 0.215 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 24.76 | mm | 0.099 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.29 | mm | 0.0252 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.47 deg, position 2 | 10.75 | mm | 0.215 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 49.4 | mm | 0.198 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.29 | mm | 0.0252 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.28 deg, position 3 | 10.75 | mm | 0.215 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 8.45724), `ih_2` (calculated 10.2864): the printed height
  is that without distortion.
