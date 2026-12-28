# Zoom lens, 12 elements, 4.4 to 75.16 mm, f/2.5 to 6.09

- lens: US8169711B2/embodiment-6
- source: US8169711B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 4.4 to 75.16
- f_number: 2.5 to 6.09
- half_field_deg: 38.39 to 2.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.4 to 75.16 mm at f/2.5
to 6.09, with a half field of 38.39 to 2.95 degrees. The table gives 6 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d22 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.5 | 38.39 | 0.7 | 34.9 | 15.8 | 2.09 | 4.38 | 8.07 | 0.99596 |
| 2 | 13.59 | 4.42 | 15.92 | 26.13 | 13.12 | 6.33 | 2.71 | 9.36 | 13.83 | 1.007316 |
| 3 | 150 | 7.51 | 1.48 | 101.56 | 1.49 | 1.49 | 19.52 | 21.14 | 10.53 | 1.001797 |
| 4 | 5.81 | 2.98 | 33.72 | 4.61 | 28.16 | 12.3 | 1.65 | 7.01 | 8.57 | 1.00616 |
| 5 | 33.76 | 5.37 | 6.55 | 59.19 | 4.13 | 5.07 | 6.85 | 8.23 | 21.02 | 1.013195 |
| 6 | 75.16 | 6.09 | 2.95 | 86.41 | 1.49 | 3.62 | 13.68 | 10.78 | 20.83 | 0.998148 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 340.091 | 1.7 | 1.8061 / 33.3 | element 1 |
| 2 | 84.993 | 4 | 1.497 / 81.5 | element 2 |
| 3 | -381.518 | 0.2 | air |  |
| 4 | 71.329 | 3.2 | 1.7725 / 49.6 | element 3 |
| 5 | 202.443 | d5 | air |  |
| 6 | 29.162 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 9.781 | 2.6 | air |  |
| 8 | 21.139 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 12.616 | 3.5 | air |  |
| 10 | -32.545 | 0.7 | 1.883 / 40.8 | element 6 |
| 11 | 78.404 | 0.2 | air |  |
| 12 | 23.282 | 2.2 | 1.94595 / 18 | element 7 |
| 13 | 1165.084 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | infinity | d15 | air |  |
| 16 | 10.449 | 3 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -78.459 | 2.21 | air | asphere |
| 18 | 32.505 | 0.7 | 1.84666 / 23.9 | element 9 |
| 19 | 11.179 | 0.7 | air |  |
| 20 | 25.703 | 2 | 1.48749 / 70.2 | element 10 |
| 21 | -22.67 | 0.3 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 16.271 | 1 | 1.48749 / 70.2 | element 11 |
| 24 | 10.044 | d24 | air |  |
| 25 | 13.957 | 2 | 1.48749 / 70.2 | element 12 |
| 26 | 38.035 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -1.30931 | 3.7064E-05 | 2.68934E-08 | -1.2239E-09 |
| 17 | 57.6692 | 3.67189E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.73 | mm | 0.0389 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.39 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 13.59 | mm | 0.0544 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.49 | mm | 0.062 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.92 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.19 | mm | 0.075 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.48 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_4 | focal length | position 4 | 5.81 | mm | 0.0232 | printed | TABLE-US-00006 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 10.23 | mm | 0.0409 | printed | TABLE-US-00006 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 33.72 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_5 | focal length | position 5 | 33.76 | mm | 0.135 | printed | TABLE-US-00006 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 22.68 | mm | 0.0907 | printed | TABLE-US-00006 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 6.55 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_6 | focal length | position 6 | 75.16 | mm | 0.301 | printed | TABLE-US-00006 or the text next to it |
| bf_6 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 6 | 22.48 | mm | 0.0899 | printed | TABLE-US-00006 or the text next to it |
| ih_6 | image height of the chief ray, magnitude | 2.95 deg, position 6 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.15145), `ih_4` (calculated 3.64878): the printed height
  is that without distortion.
