# Lens with several focus positions, 14 elements, 33.52 to 33.56 mm, f/1.42

- lens: US11036044B2/embodiment-7
- source: US11036044B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: lens with several focus positions
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.52 to 33.56
- f_number: 1.42
- half_field_deg: 32.84 to 32.81
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by CANON KABUSHIKI KAISHA from the patent "Lens system, lens
apparatus, adapter apparatus, and image pickup apparatus". It has 14 elements and one aspheric
surface. The focal length is 33.52 to 33.56 mm at f/1.42, with a half field of 32.84 to 32.81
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

| position | focal length | F-number | half field (deg) | d21 | d25 | d27 |
|---|---|---|---|---|---|---|
| 1 | 33.52 | 1.42 | 32.84 | 6.1 | 4.8 | 12.01 |
| 2 | 33.33 | 1.41 | 32.99 | 4.59 | 6.9 | 11.32 |
| 3 | 33.56 | 1.42 | 32.81 | 9.49 | 2 | 11.31 |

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
| 19 | -34.95 | 4.31 | air |  |
| 20 | 63.557 | 2.58 | 1.95906 / 17.5 | element 11 |
| 21 | 73.649 | d21 | air |  |
| 22 | 183.292 | 2 | 2.0033 / 28.3 | element 12 |
| 23 | 90.289 | 3.3 | air |  |
| 24 | 215.838 | 5 | 1.48749 / 70.2 | element 13 |
| 25 | -105.29 | d25 | air |  |
| 26 | -103.281 | 2 | 2.0033 / 28.3 | element 14 |
| 27 | -247.791 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 4.82454 | 1.27386E-05 | 2.4658E-09 | -1.63965E-11 | 1.16481E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.52 | mm | 0.134 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.01 | mm | 0.048 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.84 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 33.33 | mm | 0.133 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 11.32 | mm | 0.0453 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 32.99 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 33.56 | mm | 0.134 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 11.31 | mm | 0.0452 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.81 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 21.0944), `ih_2` (calculated 21.1011), `ih_3` (calculated
  21.0678): the printed height is that without distortion.
