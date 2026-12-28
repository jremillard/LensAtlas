# Zoom lens, 17 elements, 24.68 to 101.9 mm, f/4.12

- lens: US10594944B2/embodiment-2
- source: US10594944B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.68 to 101.9
- f_number: 4.12
- half_field_deg: 41.24 to 11.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 5 aspheric surfaces. The focal length is 24.68 to 101.9
mm at f/4.12, with a half field of 41.24 to 11.99 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.68 | 4.12 | 41.24 | 2.67 | 22.86 | 2 | 10.99 | 38.5 |
| 2 | 49.9 | 4.12 | 23.44 | 19.61 | 10.15 | 6.85 | 6.14 | 48.56 |
| 3 | 101.9 | 4.12 | 11.99 | 36.35 | 2.8 | 10.58 | 2.42 | 63.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.088 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 71.763 | 7.85 | 1.72916 / 54.7 | element 2 |
| 3 | 1901.257 | 0.15 | air |  |
| 4 | 52.18 | 5.79 | 1.804 / 46.6 | element 3 |
| 5 | 108.146 | d5 | air |  |
| 6 | 112.099 | 1.6 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 14.484 | 7.31 | air | asphere |
| 8 | -42.223 | 1.1 | 1.91082 / 35.3 | element 5 |
| 9 | 67.006 | 0.25 | air |  |
| 10 | 39.222 | 4.57 | 1.92286 / 20.9 | element 6 |
| 11 | -44.946 | 0.6 | air |  |
| 12 | -33.023 | 1.1 | 1.883 / 40.8 | element 7 |
| 13 | -166.305 | d13 | air |  |
| 14 | infinity | 0.2 | air |  |
| 15 | 43.28 | 4.25 | 1.6516 / 58.5 | element 8 |
| 16 | -516.529 | 3.15 | air |  |
| 17 | infinity | 0.2 | air | stop |
| 18 | 34.987 | 1.4 | 2.00069 / 25.5 | element 9 |
| 19 | 15.316 | 8.81 | 1.744 / 44.8 | element 10 |
| 20 | 162.173 | 0.51 | air |  |
| 21 | 38.542 | 5.59 | 1.58313 / 59.4 | element 11, asphere |
| 22 | -48.678 | d22 | air |  |
| 23 | -44.61 | 3.41 | 1.84666 / 23.9 | element 12 |
| 24 | -16.079 | 1 | 1.76802 / 49.2 | element 13 |
| 25 | 34.698 | d25 | air | asphere |
| 26 | 44.647 | 1.3 | 1.8322 / 40.1 | element 14, asphere |
| 27 | 23.373 | 10.86 | 1.59522 / 67.7 | element 15 |
| 28 | -29.94 | 0.2 | air |  |
| 29 | -75.179 | 6.88 | 1.497 / 81.5 | element 16 |
| 30 | -19.678 | 1.6 | 2.001 / 29.1 | element 17 |
| 31 | -40.793 | d31 | air |  |
| 32 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 33 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 8.04111E-06 | -2.38439E-08 | 7.86059E-12 | 1.10211E-13 | -1.50875E-16 |
| 7 | 0 | -3.07786E-08 | -7.72062E-08 | 8.40874E-10 | -8.38088E-12 | 1.69016E-14 |
| 21 | 0 | -8.14003E-06 | 3.32447E-09 | 1.2839E-10 | -4.82709E-13 | 2.03584E-15 |
| 25 | 0 | -8.90655E-06 | 6.94539E-09 | -3.02307E-11 | 1.65876E-13 | 0 |
| 26 | 0 | -3.96885E-06 | 1.12148E-08 | 1.52759E-12 | -1.03181E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.68 | mm | 0.0987 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 39.97 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.24 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 49.9 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 50.03 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.44 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 64.51 | mm | 0.258 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.99 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.8487), `ih_2` (calculated 22.4168), `ih_3` (calculated
  22.2971): the printed height is that without distortion.
