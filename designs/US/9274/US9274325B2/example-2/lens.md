# Zoom lens, 17 elements, 56.6 to 195 mm, f/4.5 to 6.45

- lens: US9274325B2/example-2
- source: US9274325B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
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
| 1 | 56.6 | 4.5 | 13.57 | 1.26 | 15.4 | 2 | 13.62 | 15 |
| 2 | 134 | 5.62 | 5.82 | 25.98 | 4.15 | 4.5 | 14.42 | 25.46 |
| 3 | 195 | 6.45 | 4.01 | 33.69 | 0.8 | 2 | 14.95 | 38.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.233 | 3.32 | 1.48749 / 70.2 | element 1 |
| 2 | 568.4 | 0.2 | air |  |
| 3 | 74.895 | 1.5 | 1.8061 / 40.9 | element 2 |
| 4 | 33.107 | 4.65 | 1.48749 / 70.2 | element 3 |
| 5 | -688.986 | d5 | air |  |
| 6 | -196.425 | 0.9 | 1.72 / 50.2 | element 4 |
| 7 | 16.602 | 2.48 | 1.84666 / 23.9 | element 5 |
| 8 | 37.983 | 2.25 | air |  |
| 9 | -30.704 | 0.9 | 1.7725 / 49.6 | element 6 |
| 10 | 821.26 | d10 | air |  |
| 11 | 23.333 | 3.55 | 1.66672 / 48.3 | element 7 |
| 12 | -106.852 | 1.9 | air |  |
| 13 | 14.545 | 4.91 | 1.497 / 81.5 | element 8 |
| 14 | -155.636 | 0.8 | 1.84666 / 23.9 | element 9 |
| 15 | 25.072 | 3.3 | air |  |
| 16 | infinity | 2.7 | air | stop |
| 17 | 98.001 | 2.2 | 1.58313 / 59.4 | element 10, asphere |
| 18 | 5000 | 3.5 | air | asphere |
| 19 | -74.327 | 1.5 | 1.8061 / 33.3 | element 11 |
| 20 | -18.713 | 0.6 | 1.6935 / 53.2 | element 12 |
| 21 | 25.53 | 3 | air |  |
| 22 | 18.069 | 2.61 | 1.48749 / 70.2 | element 13 |
| 23 | -33.595 | d23 | air |  |
| 24 | 206.259 | 0.6 | 1.6968 / 55.5 | element 14 |
| 25 | 11.588 | 1.9 | 1.54072 / 47.2 | element 15 |
| 26 | 28.358 | d26 | air |  |
| 27 | -32.336 | 3.24 | 1.762 / 40.1 | element 16 |
| 28 | -14.538 | 0.9 | 1.51633 / 64.1 | element 17 |
| 29 | -74.423 | d29 | air |  |
| 30 | infinity | 1.7 | 1.544 / 60 |  |
| 31 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | -8.67657E-05 | 7.07999E-07 | 1.38044E-08 | -1.43378E-10 | 4.71377E-13 |
| 18 | 0 | 2.91715E-05 | 1.27287E-06 | 9.55264E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 17.7 | mm | 0.0708 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.57 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 134 | mm | 0.536 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.16 | mm | 0.113 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.82 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 41.54 | mm | 0.166 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.01 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, thicknesses.
- **Doubtful values** `ih_2` (calculated 13.9417), `ih_3` (calculated 13.9361): the printed height
  is that without distortion.
