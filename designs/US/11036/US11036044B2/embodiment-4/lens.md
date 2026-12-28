# Lens with several focus positions, 15 elements, 34.19 to 34.28 mm, f/1.45

- lens: US11036044B2/embodiment-4
- source: US11036044B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: lens with several focus positions
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.19 to 34.28
- f_number: 1.45
- half_field_deg: 32.33 to 32.26
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by CANON KABUSHIKI KAISHA from the patent "Lens system, lens
apparatus, adapter apparatus, and image pickup apparatus". It has 15 elements and one aspheric
surface. The focal length is 34.19 to 34.28 mm at f/1.45, with a half field of 32.33 to 32.26
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d22 | d25 | d27 |
|---|---|---|---|---|---|---|
| 1 | 34.19 | 1.45 | 32.33 | 6.11 | 4.84 | 12.95 |
| 2 | 34.1 | 1.45 | 32.39 | 3.62 | 7.33 | 12.94 |
| 3 | 34.28 | 1.45 | 32.26 | 8.95 | 2 | 12.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 320.116 | 2.8 | 1.51633 / 64.1 | element 1 |
| 2 | 41.977 | 5.78 | air |  |
| 3 | 174.176 | 2.3 | 1.51823 / 58.9 | element 2 |
| 4 | 39.095 | 14.53 | air |  |
| 5 | 83.274 | 4.44 | 1.7725 / 49.6 | element 3 |
| 6 | -395.333 | 6.26 | air |  |
| 7 | 57.067 | 5.14 | 1.7725 / 49.6 | element 4 |
| 8 | -200.681 | 8.71 | air |  |
| 9 | 607.365 | 6.47 | 1.7725 / 49.6 | element 5 |
| 10 | -28.883 | 1.5 | 1.65412 / 39.7 | element 6 |
| 11 | 57.419 | 4.23 | air |  |
| 12 | infinity | 7.82 | air | stop |
| 13 | -19.812 | 1.6 | 1.80518 / 25.4 | element 7 |
| 14 | 162.417 | 4.9 | 1.83481 / 42.7 | element 8 |
| 15 | -75.797 | 0.2 | air | asphere |
| 16 | -470.465 | 6.6 | 1.7725 / 49.6 | element 9 |
| 17 | -32.806 | 0.2 | air |  |
| 18 | -154.187 | 6.32 | 1.7725 / 49.6 | element 10 |
| 19 | -34.95 | 4.33 | air |  |
| 20 | 103.163 | 3.1 | 1.84666 / 23.8 | element 11 |
| 21 | 217.442 | 2 | 1.62041 / 60.3 | element 12 |
| 22 | 119.842 | d22 | air |  |
| 23 | 2574.05 | 2 | 1.883 / 40.8 | element 13 |
| 24 | 88.56 | 6.33 | 1.497 / 81.5 | element 14 |
| 25 | -101.599 | d25 | air |  |
| 26 | -115.563 | 2 | 1.90366 / 31.3 | element 15 |
| 27 | -642.033 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 4.82454 | 1.27386E-05 | 2.4658E-09 | -1.63965E-11 | 1.16481E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.19 | mm | 0.137 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.95 | mm | 0.0518 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.33 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 34.1 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.94 | mm | 0.0518 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 32.39 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 34.28 | mm | 0.137 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.94 | mm | 0.0518 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.26 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 21.1059), `ih_2` (calculated 21.1145), `ih_3` (calculated
  21.0886): the printed height is that without distortion.
