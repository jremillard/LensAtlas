# Zoom lens, 16 elements, 16.4 to 78 mm, f/4 to 6.1

- lens: US9798123B2/table-25
- source: US9798123B2
- example: Table 25, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 78
- f_number: 4 to 6.1
- half_field_deg: 42.6 to 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
and 2 aspheric surfaces. The focal length is 16.4 to 78 mm at f/4 to 6.1, with a half field of 42.6
to 10.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 4 | 42.6 | 1.79 | 20.444 | 1.8 | 5.376 | 24.054146 |
| 2 | 33.53 | 5 | 22.7 | 18.436 | 9.086 | 2.97 | 2.65 | 37.710759 |
| 3 | 78 | 6.1 | 10.2 | 43.555 | 2.288 | 3.364 | 1.5 | 52.230328 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.88 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 66.236 | 6.418 | 1.618 / 63.4 | element 2 |
| 3 | 1731.861 | 0.1 | air |  |
| 4 | 60.993 | 4.955 | 1.834 / 37.2 | element 3 |
| 5 | 177.413 | d5 | air |  |
| 6 | 42.812 | 1.7 | 1.83481 / 42.7 | element 4 |
| 7 | 12.897 | 6.016 | air |  |
| 8 | -41.434 | 1 | 1.816 / 46.6 | element 5 |
| 9 | 30.351 | 1.681 | air |  |
| 10 | 25.069 | 5.106 | 1.7552 / 27.5 | element 6 |
| 11 | -27.403 | 0.513 | air |  |
| 12 | -22.894 | 1.523 | 1.6516 / 58.5 | element 7 |
| 13 | 104.642 | d13 | air |  |
| 14 | infinity | 2.071 | air | stop |
| 15 | 24.694 | 1.545 | 1.834 / 37.2 | element 8 |
| 16 | 14.183 | 3.566 | 1.6935 / 53.2 | element 9 |
| 17 | -105.065 | 0.1 | air |  |
| 18 | 19.304 | 3.267 | 1.497 / 81.6 | element 10 |
| 19 | -59.248 | 0.9 | 1.84666 / 23.8 | element 11 |
| 20 | 56.617 | d20 | air |  |
| 21 | -114.022 | 0.8 | 1.72 / 50.2 | element 12 |
| 22 | 16.363 | 2.847 | 1.8 / 29.9 | element 13 |
| 23 | 57.572 | d23 | air |  |
| 24 | 51.996 | 3.809 | 1.55332 / 71.7 | element 14, asphere |
| 25 | -26.843 | 5.454 | air | asphere |
| 26 | -45.515 | 5.085 | 1.497 / 81.6 | element 15 |
| 27 | -12.268 | 1.5 | 1.83481 / 42.7 | element 16 |
| 28 | -27.991 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 24 | 0 | -3.712E-05 | -9.621E-08 | 7.962E-10 |
| 25 | 0 | -3.986E-06 | -1.063E-07 | 7.354E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 24.05 | mm | 0.0962 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.6 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 33.53 | mm | 0.134 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.71 | mm | 0.151 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.7 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.22 | mm | 0.209 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.2 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
