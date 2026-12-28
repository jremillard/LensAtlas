# Lens with several focus positions, 14 elements, 32.49 to 32.67 mm, f/1.38

- lens: US11036044B2/embodiment-9
- source: US11036044B2
- example: Numerical Embodiment 9, TABLE-US-00009 in text.md
- type: lens with several focus positions
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.49 to 32.67
- f_number: 1.38
- half_field_deg: 33.66 to 33.52
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by CANON KABUSHIKI KAISHA from the patent "Lens system, lens
apparatus, adapter apparatus, and image pickup apparatus". It has 14 elements and one aspheric
surface. The focal length is 32.49 to 32.67 mm at f/1.38, with a half field of 33.66 to 33.52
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

| position | focal length | F-number | half field (deg) | d21 | d24 | d26 |
|---|---|---|---|---|---|---|
| 1 | 32.49 | 1.38 | 33.66 | 7.71 | 4.52 | 10.02 |
| 2 | 32.31 | 1.37 | 33.81 | 5.41 | 6.82 | 9.9 |
| 3 | 32.67 | 1.38 | 33.52 | 9.96 | 2.27 | 10.11 |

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
| 19 | -34.95 | 3.3 | air |  |
| 20 | 47.718 | 3.77 | 1.84666 / 23.8 | element 11 |
| 21 | 50.234 | d21 | air |  |
| 22 | 213.116 | 1.5 | 1.755 / 52.3 | element 12 |
| 23 | 42.705 | 9.86 | 1.497 / 81.5 | element 13 |
| 24 | -106.144 | d24 | air |  |
| 25 | -93.006 | 1.5 | 1.6516 / 58.5 | element 14 |
| 26 | -311.395 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 4.82454 | 1.27386E-05 | 2.4658E-09 | -1.63965E-11 | 1.16481E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.49 | mm | 0.13 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.02 | mm | 0.0401 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.66 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 32.31 | mm | 0.129 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 33.81 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 32.67 | mm | 0.131 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.11 | mm | 0.0404 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 33.52 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 21.0905), `ih_2` (calculated 21.1124), `ih_3` (calculated
  21.0658): the printed height is that without distortion.
