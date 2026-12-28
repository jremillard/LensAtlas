# Zoom lens, 13 elements, 5.18 to 77.83 mm, f/3.07 to 6.75

- lens: US8687283B2/example-1
- source: US8687283B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 77.83
- f_number: 3.07 to 6.75
- half_field_deg: 33.66 to 2.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 4 aspheric surfaces. The focal length is 5.18 to 77.83 mm at
f/3.07 to 6.75, with a half field of 33.66 to 2.54 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 3.07 | 33.66 | 0.68 | 15.51 | 0.83 | 3.71 | 7.92 |
| 2 | 24.84 | 5.1 | 7.91 | 9.55 | 3.12 | 13.21 | 5.64 | 6.02 |
| 3 | 77.83 | 6.75 | 2.54 | 15.59 | 0.3 | 16.02 | 10.85 | 0.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.52 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 18.752 | 4.31 | 1.497 / 81.5 | element 2 |
| 3 | 204.469 | 0.1 | air |  |
| 4 | 22.05 | 2.72 | 1.7725 / 49.6 | element 3 |
| 5 | 139.023 | d5 | air |  |
| 6 | -660.316 | 1.05 | 1.85135 / 40.1 | element 4 |
| 7 | 6.025 | 3 | air | asphere |
| 8 | -17.819 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 17.409 | 0.1 | air |  |
| 10 | 13.017 | 2.04 | 1.94595 / 18 | element 6 |
| 11 | -38.886 | 0.8 | air |  |
| 12 | infinity | 8 | 1.834 / 37.2 |  |
| 13 | infinity | 0.84 | air |  |
| 14 | -18.364 | 0.6 | 1.883 / 40.8 | element 7 |
| 15 | -60.216 | d15 | air |  |
| 16 | 9.059 | 2.61 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -25.48 | 1 | air | asphere |
| 18 | infinity | 1 | air | stop |
| 19 | 13.906 | 0.6 | 1.84666 / 23.8 | element 9 |
| 20 | 8.221 | 1.37 | air |  |
| 21 | 15.337 | 3.68 | 1.54072 / 47.2 | element 10 |
| 22 | -7.52 | 0.6 | 1.8061 / 33.3 | element 11 |
| 23 | -14.518 | d23 | air |  |
| 24 | -62.97 | 0.7 | 1.7725 / 49.6 | element 12 |
| 25 | 10.426 | d25 | air |  |
| 26 | 10.473 | 3.64 | 1.48749 / 70.2 | element 13, asphere |
| 27 | -16.978 | d27 | air |  |
| 28 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 29 | infinity | 3.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.0621059 | 6.07506E-06 | -3.4703E-06 | 2.38225E-08 | 6.5962E-09 |
| 16 | -0.402932 | -9.6964E-05 | 1.87467E-07 | -9.36504E-09 | 0 |
| 17 | 4.81084 | 1.42165E-04 | 0 | 0 | 0 |
| 26 | 0 | -1.03025E-04 | -3.33041E-07 | -1.56813E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.59 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.66 deg, position 1 | 3.45 | mm | 0.069 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.84 | mm | 0.0994 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.59 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.91 deg, position 2 | 3.45 | mm | 0.069 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 77.83 | mm | 0.311 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.59 | mm | 0.0389 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.54 deg, position 3 | 3.45 | mm | 0.069 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.06641): the printed height is that without distortion.
