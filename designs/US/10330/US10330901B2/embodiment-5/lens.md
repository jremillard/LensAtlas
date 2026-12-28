# Zoom lens, 14 elements, 4.63 to 36.54 mm, f/1.65 to 5

- lens: US10330901B2/embodiment-5
- source: US10330901B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 36.54
- f_number: 1.65 to 5
- half_field_deg: 69.2 to 8.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus having the
zoom lens and image pickup system having the zoom lens". It has 14 elements and 4 aspheric surfaces.
The focal length is 4.63 to 36.54 mm at f/1.65 to 5, with a half field of 69.2 to 8.28 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 1.65 | 69.2 | 51.4 | 3.03 | 1.78 | 7.98 |
| 2 | 9.78 | 2.6 | 31.5 | 32.12 | 5.7 | 24.86 | 1.49 |
| 3 | 36.54 | 5 | 8.28 | 3.21 | 31.67 | 27.8 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.718 | 1.9 | 1.8515 / 40.8 | element 1 |
| 2 | 21.083 | 5.13 | air |  |
| 3 | 37.849 | 1.3 | 1.59522 / 67.7 | element 2 |
| 4 | 14.759 | 10.71 | air |  |
| 5 | -41.995 | 1 | 1.59522 / 67.7 | element 3 |
| 6 | 45.061 | 0.11 | air |  |
| 7 | 31.431 | 2.04 | 1.99692 / 16.4 | element 4 |
| 8 | 60.008 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 24.806 | 3.18 | 1.85135 / 40.1 | element 5, asphere |
| 11 | -61.991 | 2.84 | air | asphere |
| 12 | 31.41 | 1.91 | 1.497 / 81.5 | element 6 |
| 13 | -120.951 | 0.6 | 1.84666 / 23.9 | element 7 |
| 14 | 19.07 | 0.76 | air |  |
| 15 | 35.194 | 2.98 | 1.497 / 81.5 | element 8 |
| 16 | -22.12 | d16 | air |  |
| 17 | -13.933 | 0.5 | 1.58313 / 59.4 | element 9, asphere |
| 18 | 25.348 | 4.44 | air | asphere |
| 19 | -33.483 | 2.67 | 1.7725 / 49.6 | element 10 |
| 20 | -15.321 | d20 | air |  |
| 21 | 22.455 | 4.12 | 1.59522 / 67.7 | element 11 |
| 22 | -56.353 | 0.7 | 1.95906 / 17.5 | element 12 |
| 23 | -110.7 | d23 | air |  |
| 24 | 21.539 | 2.34 | 1.59522 / 67.7 | element 13 |
| 25 | 1295.953 | 0.7 | 1.85478 / 24.8 | element 14 |
| 26 | 79.195 | 2.92 | air |  |
| 27 | infinity | 1.75 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.549341 | 1.58381E-06 | -1.47529E-07 | 2.00861E-09 | -1.58994E-12 |
| 11 | 0 | 2.1184E-05 | -1.47753E-07 | 1.79753E-09 | 0 |
| 17 | 0 | 3.2943E-05 | -3.13342E-08 | 5.11827E-11 | 0 |
| 18 | 8.98054 | -7.24809E-05 | -8.37788E-07 | -1.15795E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.47 | mm | 0.0179 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 69.2 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.78 | mm | 0.0391 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.47 | mm | 0.0179 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.5 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 36.54 | mm | 0.146 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.47 | mm | 0.0183 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.28 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 4.49114): printed BF 4.47 is the spaces to the image; the
  paraxial focus of the rounded data is 4.49.
