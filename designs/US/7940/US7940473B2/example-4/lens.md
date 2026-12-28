# Zoom lens, 12 elements, 5.18 to 81.78 mm, f/1.66 to 3.3

- lens: US7940473B2/example-4
- source: US7940473B2
- example: Numerical Example 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 81.78
- f_number: 1.66 to 3.3
- half_field_deg: 30.1 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 5.18 to 81.78
mm at f/1.66 to 3.3, with a half field of 30.1 to 2.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 1.66 | 30.1 | 0.6 | 26.892 | 6.886 | 8.059 | 0.908216 |
| 2 | 26.28 | 2.87 | 6.51 | 19.479 | 8.013 | 2.15 | 12.795 | 0.906199 |
| 3 | 81.78 | 3.3 | 2.1 | 26.112 | 1.38 | 10.644 | 4.301 | 0.900513 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.534 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 30.254 | 6 | 1.60311 / 60.6 | element 2 |
| 3 | -181.323 | 0.2 | air |  |
| 4 | 24.529 | 3.3 | 1.713 / 53.9 | element 3 |
| 5 | 52.679 | d5 | air |  |
| 6 | 75.4 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 6.824 | 2.092 | air |  |
| 8 | 36.855 | 0.7 | 1.84666 / 23.8 | element 5 |
| 9 | 16.925 | 1.575 | air |  |
| 10 | -28.26 | 0.65 | 1.7725 / 49.6 | element 6 |
| 11 | 28.114 | 0.108 | air |  |
| 12 | 15.271 | 1.8 | 1.92286 / 18.9 | element 7 |
| 13 | -194.27 | d13 | air |  |
| 14 | infinity | 2.051 | air | stop |
| 15 | 10.607 | 3.17 | 1.6935 / 53.2 | element 8, asphere |
| 16 | 43.216 | 3.099 | air | asphere |
| 17 | 81.313 | 0.75 | 1.84666 / 23.8 | element 9 |
| 18 | 13.505 | 0.455 | air |  |
| 19 | 15.17 | 2.4 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -143.843 | d20 | air | asphere |
| 21 | 18.438 | 3.08 | 1.63854 / 55.4 | element 11 |
| 22 | -15.365 | 0.6 | 1.84666 / 23.8 | element 12 |
| 23 | -34.828 | d23 | air |  |
| 24 | infinity | 0.7 | 1.514 / 70 |  |
| 25 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 26 | infinity | 1.154 | air |  |
| 27 | infinity | 0.7 | 1.49 / 70 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.857 | 8.33E-05 | 6.18E-08 | 8.86E-09 | 5.77E-12 |
| 16 | 0.0541 | 7.49E-08 | 1.63E-09 | 0 | 0 |
| 19 | -1.57 | -1.72E-04 | -5.33E-08 | -5.82E-08 | 0 |
| 20 | -11.9 | 5.56E-07 | 2.44E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.52 | mm | 0.0461 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.1 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 26.28 | mm | 0.105 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.26 | mm | 0.065 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.51 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 81.78 | mm | 0.327 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.78 | mm | 0.0409 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.1 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.86483): the printed height is that without distortion.
