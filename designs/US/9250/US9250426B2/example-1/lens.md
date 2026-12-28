# Zoom lens, 17 elements, 4.28 to 168.9 mm, f/1.65 to 5.6

- lens: US9250426B2/example-1
- source: US9250426B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.28 to 168.9
- f_number: 1.65 to 5.6
- half_field_deg: 35.05 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 3 aspheric surfaces. The focal length is 4.28 to 168.9
mm at f/1.65 to 5.6, with a half field of 35.05 to 1.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d23 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 4.28 | 1.65 | 35.05 | 0.65 | 29.6 | 8.28 | 3.62 |
| 2 | 62.64 | 5.13 | 2.74 | 26.53 | 3.73 | 3 | 8.9 |
| 3 | 168.9 | 5.6 | 1.02 | 30.06 | 0.2 | 11.41 | 0.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.262 | 1.3 | 1.85478 / 24.8 | element 1 |
| 2 | 39.039 | 5.29 | 1.497 / 81.5 | element 2 |
| 3 | 880.122 | 0.1 | air |  |
| 4 | 41.278 | 3.36 | 1.497 / 81.5 | element 3 |
| 5 | 152.845 | 0.1 | air |  |
| 6 | 28.647 | 3.25 | 1.58694 / 71 | element 4 |
| 7 | 69.803 | d7 | air |  |
| 8 | 88.111 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 6.14 | 2.9 | air |  |
| 10 | -18.672 | 1.42 | 1.95796 / 17.3 | element 6 |
| 11 | -9.198 | 0.4 | 2.00102 / 29.8 | element 7 |
| 12 | 33.629 | 0.1 | air |  |
| 13 | 16.312 | 2.07 | 1.95906 / 17.5 | element 8 |
| 14 | -24.89 | 0.4 | 2.00455 / 29.1 | element 9 |
| 15 | 13419.812 | d15 | air |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 15.18 | 3.04 | 1.6935 / 53.2 | element 10, asphere |
| 19 | -1969.691 | 0.1 | air | asphere |
| 20 | 24.045 | 2.01 | 1.49672 / 81.5 | element 11 |
| 21 | 441.654 | 0.1 | air |  |
| 22 | 32.05 | 0.6 | 1.98036 / 21.9 | element 12 |
| 23 | 18.046 | d23 | air |  |
| 24 | 31.212 | 1.22 | 1.55332 / 71.7 | element 13, asphere |
| 25 | -98.288 | 0.1 | air |  |
| 26 | 16.868 | 0.5 | 1.95906 / 17.5 | element 14 |
| 27 | 12.489 | 2.81 | 1.497 / 81.5 | element 15 |
| 28 | -24.06 | d28 | air |  |
| 29 | -32.61 | 0.5 | 1.94026 / 35.6 | element 16 |
| 30 | 10.653 | 2.02 | air |  |
| 31 | 29.525 | 1.07 | 1.80897 / 22.6 | element 17 |
| 32 | -26.791 | 0.5 | air |  |
| 33 | infinity | 2.2 | 1.516 / 64.2 |  |
| 34 | infinity | 3.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -4.38453E-05 | -2.40441E-07 | 2.40506E-10 | -1.16249E-11 |
| 19 | 0 | 8.67343E-06 | -1.80311E-07 | 0 | 0 |
| 24 | 0 | -1.13076E-04 | -4.92731E-07 | 1.22044E-08 | 4.38368E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.28 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.84 | mm | 0.0234 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.05 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 62.64 | mm | 0.251 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.84 | mm | 0.0313 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 2.74 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 168.9 | mm | 0.676 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.84 | mm | 0.0845 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.02 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.80051), `ih_3` (calculated 3.096): the printed height is
  that without distortion.
