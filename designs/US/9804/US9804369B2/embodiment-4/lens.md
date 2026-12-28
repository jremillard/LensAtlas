# Zoom lens, 12 elements, 4.78 to 105.09 mm, f/1.65 to 3.5

- lens: US9804369B2/embodiment-4
- source: US9804369B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.78 to 105.09
- f_number: 1.65 to 3.5
- half_field_deg: 34.19 to 1.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.78 to 105.09 mm at f/1.65
to 3.5, with a half field of 34.19 to 1.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.78 | 1.65 | 34.19 | 0.6 | 26.85 | 9.88 | 6.86 |
| 2 | 39.36 | 3.17 | 4.72 | 21.51 | 5.94 | 3.63 | 13.11 |
| 3 | 105.09 | 3.5 | 1.77 | 26.09 | 1.36 | 14.69 | 2.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.193 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 30.473 | 5.85 | 1.497 / 81.5 | element 2 |
| 3 | 216.927 | 0.15 | air |  |
| 4 | 33.402 | 3.81 | 1.6968 / 55.5 | element 3 |
| 5 | 111.16 | 0.1 | air |  |
| 6 | 32.975 | 2.42 | 1.6968 / 55.5 | element 4 |
| 7 | 65.793 | d7 | air |  |
| 8 | 57.135 | 0.5 | 1.95375 / 32.3 | element 5 |
| 9 | 6.353 | 2.17 | air |  |
| 10 | 29.455 | 0.45 | 1.83481 / 42.7 | element 6 |
| 11 | 16.502 | 1.59 | air |  |
| 12 | -16.63 | 0.45 | 1.83481 / 42.7 | element 7 |
| 13 | 33.212 | 0.15 | air |  |
| 14 | 17.374 | 1.75 | 1.95906 / 17.5 | element 8 |
| 15 | -48.984 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 9.702 | 4.58 | 1.58313 / 59.5 | element 9, asphere |
| 18 | -27.502 | 1.51 | air | asphere |
| 19 | 17.893 | 0.5 | 2.00069 / 25.5 | element 10 |
| 20 | 9.08 | d20 | air |  |
| 21 | 16.234 | 3.85 | 1.60311 / 60.6 | element 11 |
| 22 | -9.778 | 0.5 | 2.00069 / 25.5 | element 12 |
| 23 | -16.945 | d23 | air |  |
| 24 | infinity | 1.5 | 1.515 / 70 |  |
| 25 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 |
|---|---|---|---|---|
| 17 | -1.0032 | -2.97831E-06 | 3.22092E-06 | 2.35371E-08 |
| 18 | -14.1855 | 2.51531E-06 | 6.0104E-06 | -2.41285E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.78 | mm | 0.0191 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.65 | mm | 0.0466 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.19 deg, position 1 | 3.25 | mm | 0.065 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 39.36 | mm | 0.157 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.9 | mm | 0.0716 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.72 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 105.09 | mm | 0.42 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.84 | mm | 0.0525 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.77 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.08576): the printed height is that without distortion.
