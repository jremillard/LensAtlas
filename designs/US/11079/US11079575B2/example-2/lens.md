# Zoom lens, 20 elements, 72 to 194 mm, f/2.9

- lens: US11079575B2/example-2
- source: US11079575B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72 to 194
- f_number: 2.9
- half_field_deg: 10.75 to 28.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
device, and method for manufacturing variable magnification optical system". It has 20 elements with
spherical surfaces only. The focal length is 72 to 194 mm at f/2.9, with a half field of 10.75 to
28.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d29 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72 | 2.9 | 10.75 | 1.5 | 56.701 | 24.968 | 3.434 | 53.834013 |
| 2 | 135 | 2.9 | 9.975 | 37.617 | 20.584 | 21.322 | 7.08 | 53.834556 |
| 3 | 194 | 2.9 | 28.95 | 56.701 | 1.5 | 24.968 | 3.434 | 53.835818 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.091 | 2.8 | 1.84666 / 23.8 | element 1 |
| 2 | 113.985 | 7.6 | 1.49782 / 82.57 | element 2 |
| 3 | -1342.958 | 0.1 | air |  |
| 4 | 105.542 | 6.5 | 1.49782 / 82.57 | element 3 |
| 5 | 756.079 | d5 | air |  |
| 6 | 93.277 | 1.8 | 1.713 / 53.96 | element 4 |
| 7 | 35.899 | 7.963 | air |  |
| 8 | -123.058 | 1.8 | 1.51742 / 52.2 | element 5 |
| 9 | 88.115 | 0.1 | air |  |
| 10 | 55.675 | 4.15 | 1.84666 / 23.8 | element 6 |
| 11 | 239.18 | 3.827 | air |  |
| 12 | -60.29 | 1.8 | 1.51823 / 58.82 | element 7 |
| 13 | -401.012 | d13 | air |  |
| 14 | infinity | 2.5 | air | stop |
| 15 | 125.38 | 3.57 | 1.83481 / 42.73 | element 8 |
| 16 | -451.692 | 0.1 | air |  |
| 17 | 60.877 | 4.36 | 1.59319 / 67.9 | element 9 |
| 18 | 373.299 | 0.1 | air |  |
| 19 | 40.071 | 4.9 | 1.49782 / 82.57 | element 10 |
| 20 | 128.851 | 0.987 | air |  |
| 21 | 370.6 | 1.8 | 1.68893 / 31.16 | element 11 |
| 22 | 32.352 | 0.1 | air |  |
| 23 | 26.342 | 4.24 | 1.84666 / 23.8 | element 12 |
| 24 | 25.137 | d24 | air |  |
| 25 | 97.606 | 6.18 | 1.49782 / 82.57 | element 13 |
| 26 | -39.284 | 2 | 1.90366 / 31.27 | element 14 |
| 27 | -123.125 | 4.984 | air |  |
| 28 | 183.032 | 3.72 | 1.883 / 40.66 | element 15 |
| 29 | -106.025 | d29 | air |  |
| 30 | 77.498 | 3.75 | 1.84666 / 23.8 | element 16 |
| 31 | -155.434 | 1.5 | 1.90265 / 35.72 | element 17 |
| 32 | 37.559 | 2.958 | air |  |
| 33 | -5844.463 | 1.5 | 1.49782 / 82.57 | element 18 |
| 34 | 69.608 | 5.05 | air |  |
| 35 | 5387.656 | 2.8 | 1.62299 / 58.12 | element 19 |
| 36 | -112.327 | 0.1 | air |  |
| 37 | 40.488 | 3.35 | 1.49782 / 82.57 | element 20 |
| 38 | 72.067 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72 | mm | 0.288 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 10.75 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 13.6269). The patent means something else, or the number was misread.
