# Lens with several focus positions, 3 elements, 32.8 mm, f/9.37

- lens: US9995925B2/embodiment-3
- source: US9995925B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: lens with several focus positions
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.8
- f_number: 9.37
- half_field_deg: 38.03 to 27.72
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by Canon Kabushiki Kaisha from the patent "Observation optical
system, and image displaying apparatus having the same". It has 3 elements and one aspheric surface.
The focal length is 32.8 mm at f/9.37, with a half field of 38.03 to 27.72 degrees. The table gives
3 positions.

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
| 1 | 32.8 | 9.37 | 38.03 | 10 |
| 2 | 32.8 | 9.37 | 32.56 | 20 |
| 3 | 32.8 | 9.37 | 27.72 | 26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | 66.875 | 12.71 | 1.883 / 40.8 | element 1 |
| 3 | -44.74 | 1.86 | air |  |
| 4 | -35 | 4 | 1.92286 / 18.9 | element 2 |
| 5 | -80.575 | 0.15 | air |  |
| 6 | 113.807 | 11.99 | 1.59522 / 67.7 | element 3, asphere |
| 7 | -50 | 21.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.3002E-05 | 4.98066E-08 | -1.48622E-10 | 2.193E-13 | -1.24019E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.8 | mm | 0.131 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 21.72 | mm | 0.0869 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.03 deg, position 1 | 25.65 | mm | 0.513 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 32.8 | mm | 0.131 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.72 | mm | 0.0869 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 32.56 deg, position 2 | 20.94 | mm | 0.419 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 32.8 | mm | 0.131 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 21.72 | mm | 0.0869 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 27.72 deg, position 3 | 17.23 | mm | 0.345 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.7914), `ih_2` (calculated 18.2716), `ih_3` (calculated
  15.9394): the printed height is that without distortion.
