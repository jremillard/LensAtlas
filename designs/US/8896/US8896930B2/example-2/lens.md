# Zoom lens, 12 elements, 3.99 to 55.68 mm, f/1.85 to 3.3

- lens: US8896930B2/example-2
- source: US8896930B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.99 to 55.68
- f_number: 1.85 to 3.3
- half_field_deg: 29.42 to 2.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 12 elements and 2 aspheric surfaces. The focal length is 3.99 to 55.68 mm at
f/1.85 to 3.3, with a half field of 29.42 to 2.31 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.99 | 1.85 | 29.42 | 0.7 | 24.34 | 4.86 | 1.48 |
| 2 | 33.8 | 2.9 | 3.81 | 20.8 | 4.24 | 2.5 | 3.84 |
| 3 | 55.68 | 3.3 | 2.31 | 23.54 | 1.5 | 4.73 | 1.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.566 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 24.189 | 4.73 | 1.60311 / 60.6 | element 2 |
| 3 | 523.227 | 0.18 | air |  |
| 4 | 23.631 | 3.22 | 1.6968 / 55.5 | element 3 |
| 5 | 63.993 | d5 | air |  |
| 6 | 47.618 | 0.65 | 1.883 / 40.8 | element 4 |
| 7 | 5.763 | 2.78 | air |  |
| 8 | -21.692 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 17.32 | 0.56 | air |  |
| 10 | 12.571 | 1.6 | 1.92286 / 18.9 | element 6 |
| 11 | 89.965 | d11 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | 15.147 | 1.98 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -29.825 | d14 | air | asphere |
| 15 | 12.201 | 0.6 | 1.80518 / 25.4 | element 8 |
| 16 | 5.62 | 2.91 | 1.60311 / 60.6 | element 9 |
| 17 | -19.65 | d17 | air |  |
| 18 | -61.55 | 1.2 | 1.76182 / 26.5 | element 10 |
| 19 | -9.573 | 0.7 | 1.60342 / 38 | element 11 |
| 20 | 6.103 | 1.78 | air |  |
| 21 | 8.206 | 1.59 | 1.48749 / 70.2 | element 12 |
| 22 | -33.399 | 3.38 | air |  |
| 23 | infinity | 2.4 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.84777 | -3.23296E-05 | 1.50941E-06 | -6.12486E-08 | 1.44897E-09 |
| 14 | 0 | 6.55147E-05 | 5.16504E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.99 | mm | 0.016 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.96 | mm | 0.0238 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.42 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 33.8 | mm | 0.135 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.96 | mm | 0.0238 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.81 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 55.68 | mm | 0.223 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.96 | mm | 0.0278 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.31 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.14667): the printed height is that without distortion.
