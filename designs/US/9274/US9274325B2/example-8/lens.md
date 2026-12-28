# Zoom lens, 17 elements, 56.6 to 195 mm, f/4.5 to 6.45

- lens: US9274325B2/example-8
- source: US9274325B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.6 to 195
- f_number: 4.5 to 6.45
- half_field_deg: 13.57 to 4.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device provided
with the same". It has 17 elements and 2 aspheric surfaces. The focal length is 56.6 to 195 mm at
f/4.5 to 6.45, with a half field of 13.57 to 4.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 56.6 | 4.5 | 13.57 | 1.56 | 20.96 | 2 | 6.98 | 21.29 |
| 2 | 136 | 5.93 | 5.74 | 26.82 | 6.73 | 2.98 | 12.2 | 29.32 |
| 3 | 195 | 6.45 | 4.01 | 35.74 | 0.8 | 2.1 | 12.35 | 35.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.649 | 3 | 1.48749 / 70.2 | element 1 |
| 2 | 161.693 | 0.2 | air |  |
| 3 | 73.065 | 1.5 | 1.8061 / 40.9 | element 2 |
| 4 | 33.142 | 5.2 | 1.48749 / 70.2 | element 3 |
| 5 | -238.77 | d5 | air |  |
| 6 | -84.105 | 0.9 | 1.72 / 50.2 | element 4 |
| 7 | 17.89 | 2.7 | 1.84666 / 23.9 | element 5 |
| 8 | 51.604 | 1.57 | air |  |
| 9 | -57.183 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 198.37 | d10 | air |  |
| 11 | 21.412 | 3.6 | 1.66672 / 48.3 | element 7 |
| 12 | -376.397 | 1.9 | air |  |
| 13 | 16.155 | 5 | 1.497 / 81.5 | element 8 |
| 14 | -94.067 | 0.9 | 1.84666 / 23.9 | element 9 |
| 15 | 27.936 | 2.9 | air |  |
| 16 | infinity | 3.1 | air | stop |
| 17 | 126.105 | 2.2 | 1.58313 / 59.4 | element 10, asphere |
| 18 | 5000 | 3.5 | air | asphere |
| 19 | -66.878 | 1.5 | 1.8061 / 33.3 | element 11 |
| 20 | -18.09 | 0.6 | 1.6935 / 53.2 | element 12 |
| 21 | 24.983 | 3.04 | air |  |
| 22 | 17.878 | 2.8 | 1.48749 / 70.2 | element 13 |
| 23 | -31.416 | d23 | air |  |
| 24 | 3100.554 | 0.6 | 1.6968 / 55.5 | element 14 |
| 25 | 11.657 | 2 | 1.54072 / 47.2 | element 15 |
| 26 | 33.94 | d26 | air |  |
| 27 | -34.985 | 3.3 | 1.762 / 40.1 | element 16 |
| 28 | -14.261 | 1 | 1.51633 / 64.1 | element 17 |
| 29 | -188.963 | d29 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 31 | infinity | 2.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | -7.25041E-06 | 7.89743E-07 | 1.06878E-08 | -2.39056E-10 | 1.46728E-12 |
| 18 | 0 | 1.09767E-04 | 1.3992E-06 | 5.51587E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 23.99 | mm | 0.096 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.57 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 136 | mm | 0.544 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 32.02 | mm | 0.128 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.74 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 38.68 | mm | 0.155 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.01 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_3` (calculated 13.9497): the printed height is that without distortion.
