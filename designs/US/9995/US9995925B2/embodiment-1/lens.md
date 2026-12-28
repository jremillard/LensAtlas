# Lens with several focus positions, 3 elements, 54 mm, f/15.43

- lens: US9995925B2/embodiment-1
- source: US9995925B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: lens with several focus positions
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 54
- f_number: 15.43
- half_field_deg: 44.6 to 34.74
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by Canon Kabushiki Kaisha from the patent "Observation optical
system, and image displaying apparatus having the same". It has 3 elements and 3 aspheric surfaces.
The focal length is 54 mm at f/15.43, with a half field of 44.6 to 34.74 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d1 |
|---|---|---|---|---|
| 1 | 54 | 15.43 | 44.6 | 10 |
| 2 | 54 | 15.43 | 39.29 | 20 |
| 3 | 54 | 15.43 | 34.74 | 26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | 227.321 | 12.75 | 1.6968 / 55.5 | element 1, asphere |
| 3 | -41.564 | 0.15 | air |  |
| 4 | -89.228 | 4 | 1.84666 / 23.8 | element 2 |
| 5 | 443.027 | 1.74 | air |  |
| 6 | -5614.701 | 15.4 | 1.7725 / 49.6 | element 3, asphere |
| 7 | -65.143 | 46.75 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -5.38982E-06 | 9.26789E-09 | -1.39354E-11 | 6.77348E-15 | 0 |
| 6 | 0 | 3.46712E-08 | 2.77586E-10 | -2.61351E-12 | 2.81884E-15 | -8.40445E-19 |
| 7 | 0 | 1.88792E-08 | -5.57207E-10 | -2.29416E-13 | -8.72376E-17 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 54 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.75 | mm | 0.187 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.6 deg, position 1 | 53.24 | mm | 1.06 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.75 | mm | 0.187 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.29 deg, position 2 | 44.19 | mm | 0.884 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.75 | mm | 0.187 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 34.74 deg, position 3 | 37.44 | mm | 0.749 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful values** `ih_1` (calculated 41.1306), `ih_2` (calculated 36.8079), `ih_3` (calculated
  32.7693): the printed height is that without distortion.
