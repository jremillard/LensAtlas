# Zoom lens, 10 elements, 2.78 to 91.52 mm, f/1.85 to 4.5

- lens: US8964303B2/example-2
- source: US8964303B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.78 to 91.52
- f_number: 1.85 to 4.5
- half_field_deg: 33.61 to 0.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 10 elements and one aspheric surface. The focal length is 2.78 to 91.52 mm at
f/1.85 to 4.5, with a half field of 33.61 to 0.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.78 | 1.85 | 33.61 | 0.82 | 26.7 | 8.02 | 7.01 |
| 2 | 27.9 | 4.02 | 3.23 | 21.03 | 6.49 | 2.56 | 12.47 |
| 3 | 91.52 | 4.5 | 0.99 | 25.46 | 2.05 | 11.75 | 3.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.286 | 1.04 | 1.84666 / 23.8 | element 1 |
| 2 | 24.271 | 4.28 | 1.59282 / 68.6 | element 2 |
| 3 | -520.751 | 0.17 | air |  |
| 4 | 22.2 | 2.35 | 1.72 / 50.2 | element 3 |
| 5 | 52.927 | d5 | air |  |
| 6 | 69.186 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 4.883 | 2.97 | air |  |
| 8 | -19.056 | 0.62 | 1.83481 / 42.7 | element 5 |
| 9 | 13.765 | 0.17 | air |  |
| 10 | 10.172 | 1.65 | 1.95906 / 17.5 | element 6 |
| 11 | 62.913 | d11 | air |  |
| 12 | infinity | 0.75 | air | stop |
| 13 | 11.903 | 1.32 | 2.10205 / 16.8 | element 7 |
| 14 | 9.765 | 2.27 | 1.55332 / 71.7 | element 8 |
| 15 | -33.145 | d15 | air | asphere |
| 16 | 9.123 | 0.6 | 1.91082 / 35.3 | element 9 |
| 17 | 5.803 | 2.6 | 1.497 / 81.5 | element 10 |
| 18 | -18.83 | d18 | air |  |
| 19 | infinity | 1.63 | 1.51633 / 64.1 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 15 | -1.41708 | 1.59187E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.78 | mm | 0.0111 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.08 | mm | 0.0363 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.61 deg, position 1 | 1.85 | mm | 0.037 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 27.9 | mm | 0.112 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.54 | mm | 0.0582 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.23 deg, position 2 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 91.52 | mm | 0.366 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.35 | mm | 0.0458 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.99 deg, position 3 | 1.58 | mm | 0.0316 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 1.67893): the printed height is that without distortion.
