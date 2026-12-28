# Zoom lens, 14 elements, 4.68 to 140.11 mm, f/2.06 to 4.64

- lens: US11703669B2/example-6
- source: US11703669B2
- example: Numerical Example 6, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.68 to 140.11
- f_number: 2.06 to 4.64
- half_field_deg: 35.2 to 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
14 elements and 4 aspheric surfaces. The focal length is 4.68 to 140.11 mm at f/2.06 to 4.64, with a
half field of 35.2 to 1.35 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 | d24 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.68 | 2.06 | 35.2 | 0.57 | 43.31 | 12.97 | 4.73 | 0.99384 |
| 2 | 42.83 | 4.06 | 4.41 | 29.98 | 6.18 | 7.55 | 17.87 | 1.00499 |
| 3 | 140.11 | 4.64 | 1.35 | 37.34 | 1.44 | 19.07 | 3.74 | 0.940948 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.365 | 1.75 | 1.90525 / 35 | element 1 |
| 2 | 49.187 | 5.88 | 1.51556 / 78.9 | element 2 |
| 3 | -322.229 | 0.17 | air |  |
| 4 | 51.07 | 1.01 | 1.82856 / 22 | element 3 |
| 5 | 58.195 | 0.17 | air |  |
| 6 | 54.796 | 2.91 | 1.49048 / 83 | element 4 |
| 7 | 442.754 | 0.17 | air |  |
| 8 | 33.946 | 1.03 | 1.70537 / 35.1 | element 5 |
| 9 | 28.339 | 0.17 | air |  |
| 10 | 28.248 | 3.74 | 1.48952 / 83.1 | element 6 |
| 11 | 103.485 | d11 | air |  |
| 12 | 61.742 | 0.52 | 1.95375 / 32.3 | element 7, asphere |
| 13 | 8.019 | 4.89 | air |  |
| 14 | -14.12 | 1.6 | 1.69963 / 55.3 | element 8 |
| 15 | 28.617 | 0.37 | air |  |
| 16 | 22.952 | 2.05 | 1.9457 / 17.9 | element 9 |
| 17 | -95.051 | d17 | air |  |
| 18 | infinity | 1.6 | air | stop |
| 19 | 9.838 | 4.38 | 1.53775 / 74.7 | element 10, asphere |
| 20 | -48.741 | 1.72 | air | asphere |
| 21 | 25.174 | 1.23 | 1.96866 / 30.6 | element 11 |
| 22 | 8.82 | 1.2 | air |  |
| 23 | 14.561 | 3.41 | 1.62833 / 46 | element 12 |
| 24 | 106.645 | d24 | air |  |
| 25 | 20.47 | 4.51 | 1.55332 / 71.7 | element 13, asphere |
| 26 | -7.686 | 1.8 | 1.6222 / 42.7 | element 14 |
| 27 | -28.127 | d27 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A16 |
|---|---|---|---|---|---|
| 12 | 45.5044 | -2.23074E-06 | -3.29714E-07 | -3.30553E-09 | -3.94506E-17 |
| 19 | -0.0602098 | -6.97267E-05 | -3.78488E-07 | -4.17413E-09 | -4.0912E-16 |
| 20 | 16.3338 | 7.00577E-05 | -1.09817E-07 | 1.61937E-09 | -4.45716E-16 |
| 25 | 8.32144 | -1.06272E-04 | -3.79508E-07 | -5.42754E-08 | 2.41326E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.68 | mm | 0.0187 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.39 | mm | 0.0256 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.2 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 42.83 | mm | 0.171 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.53 | mm | 0.0781 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.41 deg, position 2 | 3.3 | mm | 0.066 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 140.11 | mm | 0.56 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.4 | mm | 0.0701 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.35 deg, position 3 | 3.3 | mm | 0.066 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.13368): the printed height is that without distortion.
