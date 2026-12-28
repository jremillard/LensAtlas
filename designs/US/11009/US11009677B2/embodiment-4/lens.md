# Zoom lens, 12 elements, 5.59 to 111.32 mm, f/1.65 to 3.71

- lens: US11009677B2/embodiment-4
- source: US11009677B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.59 to 111.32
- f_number: 1.65 to 3.71
- half_field_deg: 35.59 to 2.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus including
zoom lens, and image pickup system". It has 12 elements and 3 aspheric surfaces. The focal length is
5.59 to 111.32 mm at f/1.65 to 3.71, with a half field of 35.59 to 2.06 degrees. The table gives 3
positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.59 | 1.65 | 35.59 | 0.6 | 31.12 | 8.71 | 3.64 | 2.29 |
| 2 | 41.49 | 3.3 | 5.51 | 24.86 | 6.86 | 2.77 | 7.2 | 4.66 |
| 3 | 111.32 | 3.71 | 2.06 | 30.92 | 0.8 | 0.6 | 2.13 | 11.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.287 | 1.5 | 1.85478 / 24.8 | element 1 |
| 2 | 31.387 | 6.47 | 1.497 / 81.5 | element 2 |
| 3 | 2420.837 | 0.15 | air |  |
| 4 | 33.323 | 4.05 | 1.83481 / 42.7 | element 3 |
| 5 | 133.479 | d5 | air |  |
| 6 | 93.497 | 0.9 | 1.91082 / 35.3 | element 4 |
| 7 | 9.721 | 4.15 | air |  |
| 8 | 68.486 | 0.7 | 1.83481 / 42.7 | element 5 |
| 9 | 30.058 | 2.2 | air |  |
| 10 | -28.558 | 0.65 | 1.7725 / 49.6 | element 6 |
| 11 | 40.568 | 0.15 | air |  |
| 12 | 24.011 | 2.25 | 1.95906 / 17.5 | element 7 |
| 13 | -197.202 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.748 | 4.69 | 1.6935 / 53.2 | element 8, asphere |
| 16 | 208.118 | 4.12 | air |  |
| 17 | 8.327 | 0.6 | 1.95906 / 17.5 | element 9 |
| 18 | 5.452 | 3.73 | air |  |
| 19 | 12.52 | 3.39 | 1.4971 / 81.6 | element 10, asphere |
| 20 | -15.578 | d20 | air | asphere |
| 21 | -43.451 | 0.5 | 1.95375 / 32.3 | element 11 |
| 22 | 14.78 | d22 | air |  |
| 23 | 20.158 | 2.09 | 2.001 / 29.1 | element 12 |
| 24 | -41.776 | 2.64 | air |  |
| 25 | infinity | 1.72 | 1.51633 / 64.1 |  |
| 26 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.81706 | 1.16204E-04 | -3.41002E-07 | 2.78569E-09 | -2.52586E-11 |
| 19 | 1.71952 | -3.7865E-04 | -2.30365E-06 | -2.77238E-07 | 0 |
| 20 | 0 | -4.27918E-04 | -4.22893E-06 | -1.44521E-07 | -3.21495E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.59 | mm | 0.0224 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.77 | mm | 0.0231 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.59 deg, position 1 | 4 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 41.49 | mm | 0.166 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.77 | mm | 0.0231 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.51 deg, position 2 | 4 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 111.32 | mm | 0.445 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.77 | mm | 0.0557 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.06 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.75869): the printed height is that without distortion.
