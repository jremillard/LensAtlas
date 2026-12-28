# Zoom lens, 12 elements, 4.85 to 130.72 mm, f/1.65 to 4

- lens: US9804369B2/embodiment-6
- source: US9804369B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 130.72
- f_number: 1.65 to 4
- half_field_deg: 33.83 to 1.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.85 to 130.72 mm at f/1.65
to 4, with a half field of 33.83 to 1.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 1.65 | 33.83 | 0.6 | 30.77 | 12.18 | 7.95 |
| 2 | 44.37 | 3.58 | 4.19 | 24.67 | 6.69 | 4.07 | 16.06 |
| 3 | 130.72 | 4 | 1.42 | 29.96 | 1.41 | 18.08 | 2.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.317 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 35.901 | 5.76 | 1.497 / 81.5 | element 2 |
| 3 | 324.865 | 0.15 | air |  |
| 4 | 38.164 | 3.78 | 1.497 / 81.5 | element 3 |
| 5 | 129.226 | 0.1 | air |  |
| 6 | 33.475 | 2.83 | 1.6968 / 55.5 | element 4 |
| 7 | 75.447 | d7 | air |  |
| 8 | 43.553 | 0.5 | 2.001 / 29.1 | element 5 |
| 9 | 6.525 | 3.36 | air |  |
| 10 | -22.286 | 0.45 | 1.83481 / 42.7 | element 6 |
| 11 | 24.635 | 0.51 | air |  |
| 12 | 14.889 | 2.14 | 1.95906 / 17.5 | element 7 |
| 13 | -44.025 | 0.45 | 1.91082 / 35.3 | element 8 |
| 14 | 83.683 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 10.746 | 4.81 | 1.58313 / 59.5 | element 9, asphere |
| 17 | -29.106 | 1.34 | air | asphere |
| 18 | 19.418 | 0.5 | 2.00069 / 25.5 | element 10 |
| 19 | 10.168 | d19 | air |  |
| 20 | 18.284 | 3.84 | 1.60311 / 60.6 | element 11 |
| 21 | -10.896 | 0.5 | 2.00069 / 25.5 | element 12 |
| 22 | -18.746 | d22 | air |  |
| 23 | infinity | 1.5 | 1.515 / 70 |  |
| 24 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 |
|---|---|---|---|---|
| 16 | -0.99841 | 1.84306E-06 | 2.0087E-06 | 1.10851E-08 |
| 17 | -14.3239 | 2.84299E-06 | 3.54144E-06 | -1.14178E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.74 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.83 deg, position 1 | 3.25 | mm | 0.065 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 44.37 | mm | 0.177 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.85 | mm | 0.0834 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.19 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 130.72 | mm | 0.523 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.84 | mm | 0.0654 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.42 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.08603): the printed height is that without distortion.
