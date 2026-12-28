# Zoom lens, 11 elements, 5.13 to 63 mm, f/3.5 to 5.97

- lens: US8314996B2/embodiment-5
- source: US8314996B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 63
- f_number: 3.5 to 5.97
- half_field_deg: 33.59 to 3.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.13 to 63 mm
at f/3.5 to 5.97, with a half field of 33.59 to 3.52 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.5 | 33.59 | 0.85 | 20.7 | 2.5 | 5.69 | 5.21 |
| 2 | 27.56 | 4.63 | 8 | 19.5 | 3.3 | 1.5 | 6.37 | 14.5 |
| 3 | 63 | 5.97 | 3.52 | 26.21 | 1.55 | 0.5 | 21.98 | 7.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.069 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 26.3 | 2.85 | 1.497 / 81.5 | element 2 |
| 3 | 121.593 | 0.2 | air |  |
| 4 | 26.171 | 2.3 | 1.6968 / 55.5 | element 3 |
| 5 | 94.129 | d5 | air |  |
| 6 | 110.635 | 0.8 | 1.83481 / 42.7 | element 4 |
| 7 | 6.355 | 3.11 | air |  |
| 8 | -15.251 | 0.65 | 1.6968 / 55.5 | element 5 |
| 9 | 65.38 | 0.95 | air |  |
| 10 | 17.018 | 1.3 | 2 / 16 | element 6 |
| 11 | 53.947 | d11 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | 6.428 | 2.6 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -16.276 | 1.44 | air | asphere |
| 15 | 43.996 | 0.7 | 1.8061 / 33.3 | element 8 |
| 16 | 6.23 | d16 | air |  |
| 17 | 11.376 | 2.2 | 1.48749 / 70.2 | element 9 |
| 18 | -380.889 | d18 | air |  |
| 19 | 19.187 | 2.5 | 1.65844 / 50.9 | element 10 |
| 20 | -19.742 | 0.8 | 1.84666 / 23.9 | element 11 |
| 21 | -109.516 | d21 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.0775765 | -3.85283E-04 | 5.7436E-06 | -6.92005E-07 | 8.51546E-08 |
| 14 | -9.64194 | -2.31393E-05 | 1.79539E-05 | -9.53438E-07 | 1.11464E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.14 | mm | 0.0246 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.59 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 27.56 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.43 | mm | 0.0617 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.0 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 63 | mm | 0.252 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.28 | mm | 0.0331 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.52 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.99397): the printed height is that without distortion.
