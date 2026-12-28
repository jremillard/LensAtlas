# Zoom lens, 10 elements, 6 to 17.7 mm, f/2.88 to 4.63

- lens: US11789247B2/example-5
- source: US11789247B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.7
- f_number: 2.88 to 4.63
- half_field_deg: 47.2 to 24.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 6 to 17.7 mm at f/2.88 to 4.63, with a half
field of 47.2 to 24.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.88 | 47.2 | 12.98 | 1.75 | 3.26 | 5.71 |
| 2 | 9.61 | 3.55 | 37.94 | 5.99 | 4.45 | 6.55 | 4.87 |
| 3 | 17.7 | 4.63 | 24.03 | 0.98 | 8.57 | 14.33 | 2.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.713 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 7.51 | 2.52 | air |  |
| 3 | 13.871 | 0.7 | 1.55332 / 71.7 | element 2 |
| 4 | 6.667 | 4.12 | air | asphere |
| 5 | -14.591 | 0.5 | 1.497 / 81.5 | element 3 |
| 6 | 82.003 | 0.1 | air |  |
| 7 | 21.488 | 1.7 | 1.85478 / 24.8 | element 4 |
| 8 | -205.657 | d8 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 8.533 | 2.67 | 1.62263 / 58.2 | element 5, asphere |
| 11 | -22.928 | 2.8 | air | asphere |
| 12 | -34.596 | 0.4 | 1.91082 / 35.3 | element 6 |
| 13 | 6.606 | 2.88 | 1.497 / 81.5 | element 7 |
| 14 | -19.126 | 0.15 | air |  |
| 15 | 25.493 | 1.78 | 1.497 / 81.5 | element 8 |
| 16 | -13.3 | d16 | air |  |
| 17 | 159.963 | 0.5 | 1.59201 / 67 | element 9 |
| 18 | 13.238 | d18 | air | asphere |
| 19 | 112.954 | 2.39 | 1.72916 / 54.7 | element 10 |
| 20 | -26.473 | d20 | air |  |
| 21 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.71 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.34711E-04 | -5.08396E-06 | -3.51487E-08 | -9.41045E-09 | 3.50391E-10 | -6.25488E-12 |
| 10 | 0 | -1.34397E-04 | -4.85187E-07 | 7.58034E-09 | -8.54485E-10 | 0 | 0 |
| 11 | 0 | 1.903E-04 | -9.921E-07 | 1.91128E-08 | -7.82406E-10 | 0 | 0 |
| 18 | 0 | 1.53172E-04 | -2.23324E-06 | 5.13847E-08 | -1.10708E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.34 | mm | 0.0334 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.2 deg, position 1 | 6.48 | mm | 0.13 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.61 | mm | 0.0384 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 37.94 deg, position 2 | 7.5 | mm | 0.15 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.16 | mm | 0.0206 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 24.03 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.56913), `ih_2` (calculated 7.11065): the printed height
  is that without distortion.
