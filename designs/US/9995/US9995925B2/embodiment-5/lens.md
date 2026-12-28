# Lens with several focus positions, 3 elements, 45 mm, f/12.86

- lens: US9995925B2/embodiment-5
- source: US9995925B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: lens with several focus positions
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45
- f_number: 12.86
- half_field_deg: 43.74 to 33.62
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by Canon Kabushiki Kaisha from the patent "Observation optical
system, and image displaying apparatus having the same". It has 3 elements and one aspheric surface.
The focal length is 45 mm at f/12.86, with a half field of 43.74 to 33.62 degrees. The table gives 3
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
| 1 | 45 | 12.86 | 43.74 | 10 |
| 2 | 45 | 12.86 | 37.62 | 20 |
| 3 | 45 | 12.86 | 33.62 | 26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | 157.671 | 17.71 | 1.816 / 46.6 | element 1 |
| 3 | -44.74 | 3 | air |  |
| 4 | -37.87 | 4 | 1.84666 / 23.8 | element 2 |
| 5 | -71.835 | 0.15 | air |  |
| 6 | 245.302 | 19.82 | 1.53156 / 55.8 | element 3, asphere |
| 7 | -50 | 30.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -6.54253E-06 | 1.40751E-08 | -2.07698E-11 | 1.41217E-14 | -3.58207E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45 | mm | 0.18 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 30.6 | mm | 0.122 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.74 deg, position 1 | 43.06 | mm | 0.861 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.6 | mm | 0.122 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 37.62 deg, position 2 | 34.68 | mm | 0.694 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.6 | mm | 0.122 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 33.62 deg, position 3 | 29.92 | mm | 0.598 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 33.0724), `ih_2` (calculated 29.1139), `ih_3` (calculated
  26.3745): the printed height is that without distortion.
