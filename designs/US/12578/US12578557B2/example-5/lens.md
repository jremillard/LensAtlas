# Zoom lens, 14 elements, 103.16 to 387.89 mm, f/4.64 to 7.3

- lens: US12578557B2/example-5
- source: US12578557B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.16 to 387.89
- f_number: 4.64 to 7.3
- half_field_deg: 11.84 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 14 elements and one aspheric surface. The focal length is 103.16 to 387.89 mm at f/4.64 to
7.3, with a half field of 11.84 to 3.19 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d13 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103.16 | 4.64 | 11.84 | 2.11 | 61.57 | 29.18 | 13.6 | 15.98 |
| 2 | 216.79 | 6.5 | 5.7 | 61.24 | 37.67 | 15.57 | 16.18 | 50.92 |
| 3 | 387.89 | 7.3 | 3.19 | 114.6 | 27.84 | 1.86 | 27.63 | 63.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.418 | 1.5 | 1.883 / 40.8 | element 1 |
| 2 | 63.666 | 8.74 | 1.497 / 81.5 | element 2 |
| 3 | -833.69 | d3 | air |  |
| 4 | -106.403 | 1 | 1.59022 / 30.1 | element 3, asphere |
| 5 | -64.25 | 1.1 | 1.72916 / 54.7 | element 4 |
| 6 | 29.236 | 4.74 | 1.762 / 40.1 | element 5 |
| 7 | 79.904 | 1.26 | air |  |
| 8 | 94.393 | 4.99 | 1.76182 / 26.5 | element 6 |
| 9 | -71.324 | 0.15 | air |  |
| 10 | 90.907 | 5.93 | 1.497 / 81.5 | element 7 |
| 11 | -45.508 | 1.25 | 2.0509 / 26.9 | element 8 |
| 12 | 896.67 | 1.06 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 126.596 | 1.3 | 2.0509 / 26.9 | element 9 |
| 15 | 52.713 | 7.76 | 1.58313 / 59.4 | element 10 |
| 16 | -72.568 | 0.15 | air |  |
| 17 | 67.589 | 3.92 | 1.72916 / 54.7 | element 11 |
| 18 | -1930.147 | d18 | air |  |
| 19 | 509.219 | 1.15 | 1.53775 / 74.7 | element 12 |
| 20 | 28.124 | d20 | air |  |
| 21 | -57.869 | 6.04 | 1.5927 / 35.3 | element 13 |
| 22 | -22.224 | 1.6 | 1.497 / 81.5 | element 14 |
| 23 | -4514.292 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 6.85519E-07 | 4.19594E-09 | -4.15125E-11 | 2.0656E-13 | -3.86264E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.16 | mm | 0.413 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.98 | mm | 0.0639 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.84 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 216.79 | mm | 0.867 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.92 | mm | 0.204 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.7 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 387.89 | mm | 1.55 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.01 | mm | 0.252 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.19 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 22.2891), `ih_3` (calculated 22.1728): the printed height
  is that without distortion.
