# Zoom lens, 17 elements, 56.6 to 195 mm, f/4.44 to 6.45

- lens: US9274325B2/example-5
- source: US9274325B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.6 to 195
- f_number: 4.44 to 6.45
- half_field_deg: 13.57 to 4.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device provided
with the same". It has 17 elements and 2 aspheric surfaces. The focal length is 56.6 to 195 mm at
f/4.44 to 6.45, with a half field of 13.57 to 4.01 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 56.6 | 4.44 | 13.57 | 1.36 | 16.08 | 2 | 15 |
| 2 | 136 | 5.73 | 5.74 | 25.98 | 5.54 | 2.29 | 29.95 |
| 3 | 195 | 6.45 | 4.01 | 32.73 | 0.8 | 2.1 | 38.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.999 | 3 | 1.51633 / 64.1 | element 1 |
| 2 | 199.205 | 0.2 | air |  |
| 3 | 79.213 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 32.093 | 5.2 | 1.497 / 81.5 | element 3 |
| 5 | -264.415 | d5 | air |  |
| 6 | -114.148 | 0.9 | 1.713 / 53.9 | element 4 |
| 7 | 17.305 | 2.7 | 1.84666 / 23.8 | element 5 |
| 8 | 45.783 | 2.21 | air |  |
| 9 | -37.834 | 0.9 | 1.834 / 37.2 | element 6 |
| 10 | 207.695 | d10 | air |  |
| 11 | 22.376 | 3.6 | 1.8061 / 33.3 | element 7 |
| 12 | -1211.448 | 1.9 | air |  |
| 13 | 15.765 | 5 | 1.497 / 81.5 | element 8 |
| 14 | -118.529 | 0.9 | 1.92286 / 18.9 | element 9 |
| 15 | 24.712 | 2.9 | air |  |
| 16 | infinity | 3.1 | air | stop |
| 17 | 81.614 | 2.2 | 1.854 / 40.4 | element 10, asphere |
| 18 | 5000 | 3.5 | air | asphere |
| 19 | -1110.863 | 0.6 | 1.91082 / 35.3 | element 11 |
| 20 | 15.81 | 1.7 | 1.92286 / 18.9 | element 12 |
| 21 | 28.812 | 3 | air |  |
| 22 | 18.361 | 2.8 | 1.497 / 81.5 | element 13 |
| 23 | -32.586 | d23 | air |  |
| 24 | 27.025 | 2 | 1.80809 / 22.8 | element 14 |
| 25 | -44.006 | 0.6 | 2.0033 / 28.3 | element 15 |
| 26 | 17.052 | 11.54 | air |  |
| 27 | -22.892 | 3.3 | 2.001 / 29.1 | element 16 |
| 28 | -13.107 | 1 | 1.60311 / 60.6 | element 17 |
| 29 | -63.93 | d29 | air |  |
| 30 | infinity | 1.7 | 1.544 / 60 |  |
| 31 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | -6.58448E-05 | 4.20856E-07 | 8.60004E-09 | 3.74105E-12 | -5.30209E-13 |
| 18 | 0 | 7.52431E-06 | 6.99599E-07 | 1.00569E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 17.7 | mm | 0.0708 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.57 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 136 | mm | 0.544 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 32.64 | mm | 0.131 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.74 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 41.48 | mm | 0.166 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.01 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful values** `ih_2` (calculated 13.9528), `ih_3` (calculated 13.9568): the printed height
  is that without distortion.
