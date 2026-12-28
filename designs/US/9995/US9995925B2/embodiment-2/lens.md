# Lens with several focus positions, 3 elements, 48 mm, f/13.71

- lens: US9995925B2/embodiment-2
- source: US9995925B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: lens with several focus positions
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 48
- f_number: 13.71
- half_field_deg: 39.37 to 27.64
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by Canon Kabushiki Kaisha from the patent "Observation optical
system, and image displaying apparatus having the same". It has 3 elements and 3 aspheric surfaces.
The focal length is 48 mm at f/13.71, with a half field of 39.37 to 27.64 degrees. The table gives 3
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
| 1 | 48 | 13.71 | 39.37 | 10 |
| 2 | 48 | 13.71 | 34.35 | 20 |
| 3 | 48 | 13.71 | 27.64 | 26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | 285.563 | 13.05 | 1.53156 / 55.8 | element 1, asphere |
| 3 | -26.487 | 0.15 | air |  |
| 4 | -34.404 | 4 | 1.6355 / 23.9 | element 2, asphere |
| 5 | -114.385 | 1 | air |  |
| 6 | 106.685 | 17.64 | 1.53156 / 55.8 | element 3, asphere |
| 7 | -60 | 38.67 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.12503E-05 | -5.76267E-08 | 3.02125E-11 | -3.99871E-14 | 0 |
| 4 | 0 | -2.53346E-05 | 6.67721E-08 | -2.27478E-11 | 0 | 0 |
| 6 | 0 | 9.81955E-06 | -3.48881E-08 | 4.33651E-11 | -2.34247E-14 | 4.20163E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48 | mm | 0.192 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.67 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.37 deg, position 1 | 39.38 | mm | 0.788 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 48 | mm | 0.192 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.67 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.35 deg, position 2 | 32.81 | mm | 0.656 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.67 | mm | 0.155 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 27.64 deg, position 3 | 25.14 | mm | 0.503 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 31.8635), `ih_2` (calculated 28.3996), `ih_3` (calculated
  23.1524): the printed height is that without distortion.
