# Zoom lens, 14 elements, 4.35 to 140 mm, f/3.18 to 7.1

- lens: US9335528B2/example-5
- source: US9335528B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.35 to 140
- f_number: 3.18 to 7.1
- half_field_deg: 37.43 to 1.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 4.35 to 140 mm
at f/3.18 to 7.1, with a half field of 37.43 to 1.59 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.35 | 3.18 | 37.43 | 0.41 | 24.9 | 1.75 | 2.35 | 5.03 |
| 2 | 7 | 3.61 | 27.98 | 3.98 | 16.82 | 1.7 | 2.5 | 8.06 |
| 3 | 15.96 | 4.6 | 13.65 | 11.86 | 8.97 | 2.03 | 2.5 | 14.06 |
| 4 | 72.01 | 5.65 | 3.08 | 26.07 | 1.91 | 6.71 | 9.12 | 12.53 |
| 5 | 140 | 7.1 | 1.59 | 28.65 | 0.9 | 6 | 19.86 | 2.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.451 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 25.778 | 3.8 | 1.497 / 81.5 | element 2 |
| 3 | -1013.903 | 0.05 | air |  |
| 4 | 27.958 | 2.2 | 1.60311 / 60.6 | element 3 |
| 5 | 82.604 | d5 | air |  |
| 6 | 88.536 | 0.45 | 1.83481 / 42.7 | element 4 |
| 7 | 5.709 | 3.8 | air |  |
| 8 | -19.785 | 0.35 | 1.83481 / 42.7 | element 5 |
| 9 | 19.785 | 0.05 | air |  |
| 10 | 12.271 | 1.7 | 1.95906 / 17.5 | element 6 |
| 11 | 100.103 | d11 | air |  |
| 12 | infinity | -0.5 | air |  |
| 13 | 7.216 | 2.1 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -38.908 | 1.34 | air | asphere |
| 15 | infinity | 0.76 | air | stop |
| 16 | 7.942 | 0.4 | 1.84666 / 23.9 | element 8 |
| 17 | 5.056 | 0.42 | air |  |
| 18 | 8.016 | 2.2 | 1.4971 / 81.6 | element 9, asphere |
| 19 | -62.823 | 0 | air | asphere |
| 20 | infinity | d20 | air |  |
| 21 | -27.161 | 0.4 | 1.7725 / 49.6 | element 10 |
| 22 | 6.182 | 1.35 | 1.69895 / 30.1 | element 11 |
| 23 | 30.566 | d23 | air |  |
| 24 | 18.968 | 2.9 | 1.83481 / 42.7 | element 12 |
| 25 | -13.831 | 0.4 | 1.92286 / 18.9 | element 13 |
| 26 | -45.451 | d26 | air |  |
| 27 | -12.725 | 1 | 1.51633 / 64.1 | element 14 |
| 28 | -11.48 | 0.46 | air |  |
| 29 | infinity | 1 | 1.51633 / 64.1 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.323201 | 5.01652E-05 | -7.97668E-06 | -7.26346E-07 |
| 14 | 38.0739 | 7.07513E-04 | -3.71831E-05 | 0 |
| 18 | -0.016123 | 1.37402E-03 | -5.25649E-05 | -3.59959E-07 |
| 19 | 0 | 8.61308E-04 | -4.12336E-05 | -1.17425E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.35 | mm | 0.0174 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.12 | mm | 0.00848 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.43 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.12 | mm | 0.00848 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.98 deg, position 2 | 3.72 | mm | 0.0744 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 15.96 | mm | 0.0638 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.12 | mm | 0.00848 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.65 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 72.01 | mm | 0.288 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.12 | mm | 0.036 | printed | TABLE-US-00005 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 3.08 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 140 | mm | 0.56 | printed | TABLE-US-00005 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 2.12 | mm | 0.07 | printed | TABLE-US-00005 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 1.59 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.92175), `ih_2` (calculated 3.56923), `ih_4` (calculated
  3.78224): the printed height is that without distortion.
