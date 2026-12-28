# Zoom lens, 11 elements, 3.63 to 72.4 mm, f/1.85 to 3.5

- lens: US8134783B2/embodiment-7
- source: US8134783B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.63 to 72.4
- f_number: 1.85 to 3.5
- half_field_deg: 28.85 to 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the zoom lens system". It has 11 elements and 2 aspheric surfaces. The focal length is
3.63 to 72.4 mm at f/1.85 to 3.5, with a half field of 28.85 to 1.58 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 3.63 | 1.85 | 28.85 | 0.55 | 22.55 | 5.79 | 6.52 |
| 2 | 9.85 | 2.2 | 11.48 | 10.8 | 12.3 | 3.21 | 9.1 |
| 3 | 72.4 | 3.5 | 1.58 | 21.05 | 2.05 | 9.44 | 2.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.915 | 0.8 | 1.8466 / 23.4 | element 1 |
| 2 | 23.633 | 0.5 | 2.008 / 10.2 | element 2 |
| 3 | 23.135 | 4.54 | 1.60311 / 60.6 | element 3 |
| 4 | -378.88 | 0.2 | air |  |
| 5 | 20.801 | 2.7 | 1.6968 / 55.5 | element 4 |
| 6 | 54.133 | d6 | air |  |
| 7 | 35.062 | 0.8 | 1.883 / 40.8 | element 5 |
| 8 | 6.518 | 2.31 | air |  |
| 9 | -21.225 | 0.5 | 1.7725 / 49.6 | element 6 |
| 10 | 7.227 | 0.88 | air |  |
| 11 | 9.085 | 1.49 | 1.92286 / 18.9 | element 7 |
| 12 | 32.295 | d12 | air |  |
| 13 | infinity | 1.56 | air | stop |
| 14 | 7.193 | 3.37 | 1.58313 / 59.4 | element 8, asphere |
| 15 | -35.55 | 0.15 | air | asphere |
| 16 | 11.989 | 0.7 | 1.84666 / 23.8 | element 9 |
| 17 | 6.706 | d17 | air |  |
| 18 | 12.631 | 3 | 1.48749 / 70.2 | element 10 |
| 19 | -5.729 | 0.6 | 1.8061 / 33.3 | element 11 |
| 20 | -9.788 | d20 | air |  |
| 21 | infinity | 2 | 1.51633 / 64.1 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -0.568472 | -1.47503E-05 | -3.14527E-07 | -3.33402E-09 |
| 15 | -19.7217 | 2.05875E-04 | -2.87688E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.63 | mm | 0.0145 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.84 | mm | 0.0354 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.85 deg, position 1 | 2 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.85 | mm | 0.0394 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.42 | mm | 0.0457 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.48 deg, position 2 | 2 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 72.4 | mm | 0.29 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.19 | mm | 0.0362 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.58 deg, position 3 | 2 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.90683): the printed height is that without distortion.
