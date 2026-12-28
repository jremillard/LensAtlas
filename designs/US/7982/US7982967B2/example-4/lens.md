# Zoom lens, 12 elements, 4.41 to 17.98 mm, f/2.87 to 3.91

- lens: US7982967B2/example-4
- source: US7982967B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.41 to 17.98
- f_number: 2.87 to 3.91
- half_field_deg: 39.38 to 12.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.41 to 17.98
mm at f/2.87 to 3.91, with a half field of 39.38 to 12.16 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.41 | 2.87 | 39.38 | 0.7 | 28.88 | 8.13 | 1.51 | 3.35 | 8.34 | 1.005891 |
| 2 | 8.1 | 3.36 | 25.57 | 6.29 | 14.44 | 5.35 | 2.4 | 3.95 | 12.34 | 0.998492 |
| 3 | 125.6 | 5.91 | 1.77 | 55.29 | 1.47 | 1.47 | 13.82 | 13.75 | 9.67 | 1.012021 |
| 4 | 4.91 | 2.95 | 38.25 | -0.85 | 24.29 | 6.85 | 1.7 | 2.69 | 9.55 | 1.005763 |
| 5 | 17.98 | 3.91 | 12.16 | 27.8 | 6.35 | 6.54 | 3.53 | 7.91 | 14.91 | 1.011834 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.663 | 1.7 | 1.8061 / 33.3 | element 1 |
| 2 | 44.307 | 5.3 | 1.497 / 81.5 | element 2 |
| 3 | -613.98 | 0.2 | air |  |
| 4 | 45.199 | 4 | 1.60311 / 60.6 | element 3 |
| 5 | 211.633 | d5 | air |  |
| 6 | 38.681 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 9.6 | 2.8 | air |  |
| 8 | 31.721 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 9.518 | 3.2 | air |  |
| 10 | -34.586 | 0.7 | 1.883 / 40.8 | element 6 |
| 11 | 434.24 | 0.2 | air |  |
| 12 | 18.107 | 2 | 1.94595 / 18 | element 7 |
| 13 | 122.065 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.468 | 3 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -38.643 | 3.95 | air | asphere |
| 17 | 39.846 | 0.7 | 1.84666 / 23.9 | element 9 |
| 18 | 9.348 | 0.6 | air |  |
| 19 | 18.711 | 2 | 1.48749 / 70.2 | element 10 |
| 20 | -21.472 | 0.3 | air |  |
| 21 | infinity | d21 | air |  |
| 22 | -13.247 | 1 | 1.48749 / 70.2 | element 11 |
| 23 | -22.6 | d23 | air |  |
| 24 | 26.314 | 2 | 1.48749 / 70.2 | element 12 |
| 25 | -26.032 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.590255 | -5.37746E-05 | -5.67193E-07 | 1.40988E-08 |
| 16 | -10.3304 | -1.48888E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.38 deg, position 1 | 3.62 | mm | 0.0724 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.57 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 125.6 | mm | 0.502 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.33 | mm | 0.0628 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.77 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 4.91 | mm | 0.0196 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 11.21 | mm | 0.0448 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 38.25 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 17.98 | mm | 0.0719 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 16.57 | mm | 0.0663 | printed | TABLE-US-00004 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 12.16 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.43085), `ih_4` (calculated 3.55315), `ih_5` (calculated
  3.96119): the printed height is that without distortion.
