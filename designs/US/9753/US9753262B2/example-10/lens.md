# Zoom lens, 10 elements, 12.87 to 48.65 mm, f/2.8 to 5

- lens: US9753262B2/example-10
- source: US9753262B2
- example: Numerical Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.87 to 48.65
- f_number: 2.8 to 5
- half_field_deg: 35.47 to 13.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus having the
same". It has 10 elements and 8 aspheric surfaces. The focal length is 12.87 to 48.65 mm at f/2.8 to
5, with a half field of 35.47 to 13.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.87 | 2.8 | 35.47 | 29.1 | 5.86 | 1.92 | 1.6 | 2.99 | 0.8 |
| 2 | 22.92 | 3.5 | 24.54 | 11.05 | 4.51 | 2.75 | 4.12 | 3.67 | 6.49 |
| 3 | 48.65 | 5 | 13.02 | 0.23 | 2.38 | 5.07 | 10.27 | 14.3 | 8.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.276 | 1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 16.381 | 3 | air | asphere |
| 3 | 48.915 | 2.13 | 2.00178 / 19.3 | element 2, asphere |
| 4 | -350 | d4 | air |  |
| 5 | infinity | -0.1 | air |  |
| 6 | 21.227 | 3.16 | 1.76773 / 42.1 | element 3, asphere |
| 7 | -78.169 | 0.5 | air | asphere |
| 8 | 15.085 | 3.05 | 1.59895 / 60.6 | element 4 |
| 9 | 255.766 | 0.5 | 1.86464 / 25.2 | element 5 |
| 10 | 14.543 | 4.83 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 26.392 | 3.1 | 1.61004 / 58.5 | element 6 |
| 13 | -26.476 | d13 | air | asphere |
| 14 | -18.482 | 1 | 1.84792 / 31.1 | element 7 |
| 15 | -42.46 | d15 | air |  |
| 16 | 32.191 | 1.78 | 1.48749 / 70.2 | element 8 |
| 17 | 557.9 | 1.36 | air |  |
| 18 | -26.567 | 0.7 | 1.85135 / 40.1 | element 9, asphere |
| 19 | 43.595 | d19 | air | asphere |
| 20 | 58.781 | 4 | 1.9285 / 32.3 | element 10 |
| 21 | -60.35 | d21 | air |  |
| 22 | infinity | 1.55 | 1.51633 / 64.1 |  |
| 23 | infinity | 3.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.00823E-05 | -1.57006E-07 | 2.26494E-10 |
| 2 | 0 | -1.03596E-05 | 2.20297E-07 | -1.61008E-09 |
| 3 | 0 | -5.52506E-06 | 1.62466E-07 | -2.01311E-10 |
| 6 | -1.09851 | 1.73912E-06 | 2.45034E-08 | 0 |
| 7 | 0 | 4.19774E-06 | 2.73507E-08 | 0 |
| 13 | 0 | 0 | 5.7363E-08 | 9.30443E-10 |
| 18 | 0 | -5.298E-05 | 1.42281E-06 | -1.73106E-08 |
| 19 | 0 | -1.26377E-05 | 1.1415E-06 | -1.34628E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.87 | mm | 0.0515 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.47 deg, position 1 | 9.17 | mm | 0.183 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 22.92 | mm | 0.0917 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.82 | mm | 0.0433 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.54 deg, position 2 | 10.46 | mm | 0.209 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 48.65 | mm | 0.195 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.41 | mm | 0.0496 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.02 deg, position 3 | 11.25 | mm | 0.225 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 7.86873), `ih_2` (calculated 10.0135): the printed height
  is that without distortion.
