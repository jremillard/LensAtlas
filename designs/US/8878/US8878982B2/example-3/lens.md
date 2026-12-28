# Zoom lens, 13 elements, 4.61 to 45.93 mm, f/1.44 to 3

- lens: US8878982B2/example-3
- source: US8878982B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 45.93
- f_number: 1.44 to 3
- half_field_deg: 27.02 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 13 elements and 2 aspheric surfaces. The focal length is 4.61 to 45.93 mm at
f/1.44 to 3, with a half field of 27.02 to 2.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.61 | 1.44 | 27.02 | 0.8 | 11 | 12.39 | 5.37 | 1.5 |
| 2 | 18.75 | 2.6 | 6.86 | 15.28 | 4.99 | 3.93 | 2.63 | 4.24 |
| 3 | 45.93 | 3 | 2.8 | 20.37 | 2 | 1.83 | 5.37 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.931 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 18.332 | 3.76 | 1.60311 / 60.6 | element 2 |
| 3 | 84.348 | 0.25 | air |  |
| 4 | 23.8 | 2.44 | 1.804 / 46.6 | element 3 |
| 5 | 88.718 | d5 | air |  |
| 6 | 35.178 | 0.65 | 1.883 / 40.8 | element 4 |
| 7 | 5.8 | 3.29 | air |  |
| 8 | -18.336 | 0.6 | 1.60311 / 60.6 | element 5 |
| 9 | 18.548 | 0.2 | air |  |
| 10 | 11.368 | 1.48 | 1.94595 / 18 | element 6 |
| 11 | 29.301 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 22.72 | 2.69 | 1.72903 / 54 | element 7, asphere |
| 14 | -15.316 | 0.3 | air | asphere |
| 15 | -50.081 | 0.87 | 1.84666 / 23.9 | element 8 |
| 16 | 24.256 | 0.86 | air |  |
| 17 | 17.077 | 4.35 | 1.48749 / 70.2 | element 9 |
| 18 | -11.272 | 1.8 | air |  |
| 19 | -33.506 | 1.49 | 1.84666 / 23.9 | element 10 |
| 20 | -12.298 | 0.6 | 1.60311 / 60.6 | element 11 |
| 21 | 10.427 | d21 | air |  |
| 22 | 12.998 | 3.79 | 1.804 / 46.6 | element 12 |
| 23 | -8.716 | 0.87 | 1.92286 / 18.9 | element 13 |
| 24 | -33.809 | d24 | air |  |
| 25 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 26 | infinity | 4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 |
|---|---|---|---|
| 13 | -10.03 | -1.652E-05 | -1.54E-07 |
| 14 | -4.603 | -1.234E-05 | 7.228E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.78 | mm | 0.0271 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.02 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 18.75 | mm | 0.075 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.52 | mm | 0.0381 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.86 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 45.93 | mm | 0.184 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.78 | mm | 0.0271 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
