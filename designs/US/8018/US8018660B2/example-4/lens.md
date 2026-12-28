# Zoom lens, 10 elements, 3.8 to 52.43 mm, f/1.85 to 2.93

- lens: US8018660B2/example-4
- source: US8018660B2
- example: Numerical Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 52.43
- f_number: 1.85 to 2.93
- half_field_deg: 25.35 to 1.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 3.8 to 52.43 mm
at f/1.85 to 2.93, with a half field of 25.35 to 1.97 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.8 | 1.85 | 25.35 | 0.65 | 20.84 | 4.41 | 7.27 |
| 2 | 23.36 | 2.29 | 4.41 | 15.56 | 5.93 | 2.03 | 9.66 |
| 3 | 52.43 | 2.93 | 1.97 | 19.29 | 2.2 | 6.73 | 4.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.563 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 17.233 | 3.65 | 1.6968 / 55.5 | element 2 |
| 3 | 95.909 | 0.2 | air |  |
| 4 | 20.115 | 2.49 | 1.713 / 53.9 | element 3 |
| 5 | 44.929 | d5 | air |  |
| 6 | 27.958 | 0.75 | 1.83481 / 42.7 | element 4 |
| 7 | 4.668 | 2.04 | air |  |
| 8 | -23.844 | 0.7 | 1.804 / 46.6 | element 5 |
| 9 | 12.368 | 0.7 | air |  |
| 10 | 10.214 | 1.3 | 1.92286 / 18.9 | element 6 |
| 11 | 50.247 | d11 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 7.898 | 3.25 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -14.208 | 0.5 | air | asphere |
| 15 | 101.527 | 0.7 | 2.00069 / 25.5 | element 8 |
| 16 | 12.973 | d16 | air |  |
| 17 | 20.095 | 0.4 | 2.00069 / 25.5 | element 9 |
| 18 | 12.8 | 1.3 | 1.722 / 67 | element 10 |
| 19 | -17.649 | d19 | air |  |
| 20 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.263365 | -1.70414E-05 | 1.17295E-05 | 2.82997E-07 | 7.52104E-10 |
| 14 | -11.0995 | 1.95663E-04 | 2.58455E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.26 | mm | 0.037 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 25.35 deg, position 1 | 1.8 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 23.36 | mm | 0.0934 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.64 | mm | 0.0466 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.41 deg, position 2 | 1.8 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 52.43 | mm | 0.21 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.95 | mm | 0.0278 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.97 deg, position 3 | 1.8 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 1.73159): the printed height is that without distortion.
