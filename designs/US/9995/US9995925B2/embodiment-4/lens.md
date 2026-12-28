# Lens with several focus positions, 3 elements, 70.11 mm, f/20.03

- lens: US9995925B2/embodiment-4
- source: US9995925B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: lens with several focus positions
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70.11
- f_number: 20.03
- half_field_deg: 46.36 to 37.69
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by Canon Kabushiki Kaisha from the patent "Observation optical
system, and image displaying apparatus having the same". It has 3 elements and one aspheric surface.
The focal length is 70.11 mm at f/20.03, with a half field of 46.36 to 37.69 degrees. The table
gives 3 positions.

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
| 1 | 70.11 | 20.03 | 46.36 | 10 |
| 2 | 70.11 | 20.03 | 40.61 | 20 |
| 3 | 70.11 | 20.03 | 37.69 | 26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | 595.264 | 12.88 | 1.854 / 40.4 | element 1 |
| 3 | -60.287 | 2 | air |  |
| 4 | -51.894 | 4 | 1.92286 / 18.9 | element 2 |
| 5 | -151.971 | 1.92 | air |  |
| 6 | -145.86 | 13.04 | 1.85135 / 40.1 | element 3, asphere |
| 7 | -52.632 | 67.56 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.81779E-06 | 4.52965E-09 | -5.27046E-12 | 3.29024E-15 | -8.52182E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70.11 | mm | 0.28 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 67.56 | mm | 0.27 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.36 deg, position 1 | 73.51 | mm | 1.47 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 70.11 | mm | 0.28 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.56 | mm | 0.27 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.61 deg, position 2 | 60.11 | mm | 1.2 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 70.11 | mm | 0.28 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.56 | mm | 0.27 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 37.69 deg, position 3 | 54.16 | mm | 1.08 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 58.258), `ih_2` (calculated 51.2531), `ih_3` (calculated
  47.7236): the printed height is that without distortion.
