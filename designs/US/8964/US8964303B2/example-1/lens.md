# Zoom lens, 10 elements, 2.89 to 91.57 mm, f/1.85 to 4.5

- lens: US8964303B2/example-1
- source: US8964303B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.89 to 91.57
- f_number: 1.85 to 4.5
- half_field_deg: 31.37 to 1.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and one aspheric surface. The focal length is 2.89 to 91.57 mm at
f/1.85 to 4.5, with a half field of 31.37 to 1.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.89 | 1.85 | 31.37 | 0.5 | 26.95 | 7.85 | 7.28 |
| 2 | 25.27 | 3.97 | 3.64 | 20.28 | 7.17 | 2.9 | 12.23 |
| 3 | 91.57 | 4.5 | 1.01 | 25.22 | 2.23 | 12.59 | 2.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.94 | 1.05 | 1.84666 / 23.9 | element 1 |
| 2 | 23.862 | 4.3 | 1.60311 / 60.6 | element 2 |
| 3 | -473.951 | 0.17 | air |  |
| 4 | 22.08 | 2.4 | 1.713 / 53.9 | element 3 |
| 5 | 51.21 | d5 | air |  |
| 6 | 24.701 | 0.6 | 1.804 / 46.6 | element 4 |
| 7 | 4.65 | 3.2 | air |  |
| 8 | -21.24 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 11.919 | 0.55 | air |  |
| 10 | 9.756 | 1.45 | 1.95906 / 17.5 | element 6 |
| 11 | 27.784 | d11 | air |  |
| 12 | infinity | 0.9 | air | stop |
| 13 | 12.152 | 0.6 | 1.95906 / 17.5 | element 7 |
| 14 | 9.697 | 2.35 | 1.58313 / 59.4 | element 8 |
| 15 | -39.554 | d15 | air | asphere |
| 16 | 9.358 | 0.6 | 1.90366 / 31.3 | element 9 |
| 17 | 5.83 | 2.52 | 1.48749 / 70.2 | element 10 |
| 18 | -17.932 | d18 | air |  |
| 19 | infinity | 1.63 | 1.51633 / 64.1 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 15 | -7.42118 | 1.23507E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.89 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.35 | mm | 0.0374 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.37 deg, position 1 | 1.76 | mm | 0.0352 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 25.27 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.31 | mm | 0.0572 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.64 deg, position 2 | 1.61 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 91.57 | mm | 0.366 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.61 | mm | 0.0458 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.01 deg, position 3 | 1.61 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful value** `ih_1` (calculated 1.68503): the printed angle 31.37 equals atan(Y/f), ignoring
  the barrel distortion; the traced chief ray reaches 1.685 against the printed image height 1.76.
