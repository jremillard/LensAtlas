# Zoom lens, 18 elements, 24.63 to 34.1 mm, f/3.6

- lens: US8970967B2/example-6
- source: US8970967B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.63 to 34.1
- f_number: 3.6
- half_field_deg: 39.4 to 30.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image-pickup apparatus having the
same, and image projection apparatus having the same". It has 18 elements and 3 aspheric surfaces.
The focal length is 24.63 to 34.1 mm at f/3.6, with a half field of 39.4 to 30.67 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d13 | d21 |
|---|---|---|---|---|---|---|
| 1 | 24.63 | 3.6 | 39.4 | 6.2 | 40.9 | 1 |
| 2 | 29.05 | 3.6 | 34.84 | 4.8 | 24.91 | 18.39 |
| 3 | 34.1 | 3.6 | 30.67 | 6.73 | 5.59 | 35.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.836 | 2.2 | 1.804 / 46.6 | element 1 |
| 2 | 33.451 | 10 | air |  |
| 3 | 125.281 | 3.5 | 1.58313 / 59.4 | element 2, asphere |
| 4 | 47.259 | 11.55 | air |  |
| 5 | -69.97 | 0.1 | 1.61937 / 19.2 | element 3, asphere |
| 6 | -92.25 | 5 | 1.59282 / 68.6 | element 4 |
| 7 | 111.538 | 8.3 | air |  |
| 8 | 102.731 | 7.67 | 1.762 / 40.1 | element 5 |
| 9 | -97.119 | 0.15 | air |  |
| 10 | 58.954 | 3 | 1.6968 / 55.5 | element 6 |
| 11 | 42.312 | d11 | air |  |
| 12 | 98.532 | 3.01 | 1.6968 / 55.5 | element 7 |
| 13 | 210.563 | d13 | air |  |
| 14 | -644.972 | 1.61 | 1.84666 / 23.8 | element 8 |
| 15 | -369.084 | 5.1 | air |  |
| 16 | -56.889 | 5 | 1.738 / 32.3 | element 9 |
| 17 | 163.511 | 0.3 | air |  |
| 18 | 78.646 | 5.15 | 1.6968 / 55.5 | element 10 |
| 19 | -111.89 | 1.2 | air |  |
| 20 | -1913.358 | 3.1 | 1.6779 / 54.9 | element 11 |
| 21 | -67.715 | d21 | air | asphere |
| 22 | infinity | 11.4 | air | stop |
| 23 | 43.264 | 4.35 | 1.76182 / 26.5 | element 12 |
| 24 | -42.628 | 0.5 | air |  |
| 25 | -37.861 | 3.8 | 1.834 / 37.2 | element 13 |
| 26 | 28.124 | 22.9 | air |  |
| 27 | -239.459 | 10.88 | 1.497 / 81.5 | element 14 |
| 28 | -28.861 | 1.6 | air |  |
| 29 | -37.186 | 2.8 | 1.8061 / 33.3 | element 15 |
| 30 | -58.402 | 0.5 | air |  |
| 31 | -1522.204 | 7.01 | 1.497 / 81.5 | element 16 |
| 32 | -55.063 | 0.15 | air |  |
| 33 | 83.388 | 2.2 | 1.8 / 29.8 | element 17 |
| 34 | 37.583 | 10.39 | 1.59282 / 68.6 | element 18 |
| 35 | 1709.263 | 6.2 | air |  |
| 36 | infinity | 50 | 1.51633 / 64.1 |  |
| 37 | infinity | 0 | air |  |
| 38 | infinity | 36 | 1.6968 / 55.5 |  |
| 39 | infinity | 1.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.40404E-06 | 4.52688E-11 | 3.06922E-13 | 2.8708E-16 |
| 5 | 0 | -2.69087E-07 | 0 | 0 | 0 |
| 21 | -1.28368 | 5.21342E-07 | 2.92634E-09 | -1.78291E-11 | 3.32315E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.63 | mm | 0.0985 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.4 deg, position 1 | 20.23 | mm | 0.405 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 29.05 | mm | 0.116 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.84 deg, position 2 | 20.23 | mm | 0.405 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 34.1 | mm | 0.136 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 30.67 deg, position 3 | 20.23 | mm | 0.405 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_3` (calculated 20.7275): the printed height is that without distortion.
