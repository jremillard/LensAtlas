# Zoom lens, 12 elements, 4.49 to 132.47 mm, f/1.44 to 4.6

- lens: US8570663B2/example-3
- source: US8570663B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.49 to 132.47
- f_number: 1.44 to 4.6
- half_field_deg: 33.76 to 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the zoom lens". It has 12 elements and 3 aspheric surfaces. The focal length is 4.49 to 132.47
mm at f/1.44 to 4.6, with a half field of 33.76 to 1.3 degrees. The table gives 4 positions.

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
| 1 | 4.49 | 1.44 | 33.76 | 0.6 | 26.4 | 11.75 | 11.2 |
| 2 | 43.47 | 2.74 | 3.95 | 20.77 | 6.23 | 4.31 | 18.64 |
| 3 | 89.44 | 3.45 | 1.92 | 24.46 | 2.54 | 12.35 | 10.59 |
| 4 | 132.47 | 4.6 | 1.3 | 25.2 | 1.8 | 19.1 | 3.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.34 | 1.25 | 2.00069 / 25.5 | element 1 |
| 2 | 30.07 | 5.85 | 1.497 / 81.5 | element 2 |
| 3 | 176.956 | 0.15 | air |  |
| 4 | 31.963 | 4.42 | 1.59522 / 67.7 | element 3 |
| 5 | 197.84 | 0.1 | air |  |
| 6 | 26.575 | 2.12 | 1.59522 / 67.7 | element 4 |
| 7 | 43.716 | d7 | air |  |
| 8 | 49.443 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 5.843 | 3.17 | air |  |
| 10 | -18.179 | 0.4 | 1.91082 / 35.3 | element 6 |
| 11 | 43.885 | 0.12 | air |  |
| 12 | 13.4 | 2.42 | 1.95906 / 17.5 | element 7 |
| 13 | -21.705 | 0.4 | 1.91082 / 35.3 | element 8 |
| 14 | 46.734 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 10.759 | 4.79 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -37.365 | 0.1 | air | asphere |
| 18 | 28.102 | 0.55 | 2.001 / 29.1 | element 10 |
| 19 | 10.77 | d19 | air |  |
| 20 | 16.499 | 3.98 | 1.55332 / 71.7 | element 11, asphere |
| 21 | -12.41 | 0.5 | 1.94595 / 18 | element 12 |
| 22 | -17.197 | d22 | air |  |
| 23 | infinity | 3 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A11 |
|---|---|---|---|---|---|---|---|---|
| 16 | -1.03526 | 0 | 8.04291E-07 | 0 | 5.49169E-08 | 0 | -7.95157E-10 | 1.59096E-12 |
| 17 | -15.6411 | 0 | 5.6809E-06 | 0 | -5.19224E-08 | 0 | 0 | 0 |
| 20 | 0.0409148 | -6.34315E-05 | 0 | -1.71996E-07 | 0 | -2.89251E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.49 | mm | 0.018 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.18 | mm | 0.0567 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.76 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 43.47 | mm | 0.174 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 21.61 | mm | 0.0864 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.95 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 89.44 | mm | 0.358 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.57 | mm | 0.0543 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.92 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 132.47 | mm | 0.53 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.82 | mm | 0.0662 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 1.3 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.85612): the printed height is that without distortion.
