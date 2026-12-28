# Zoom lens, 9 elements, 6 to 12.57 mm, f/2.06 to 4.12

- lens: US11789247B2/example-3
- source: US11789247B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 12.57
- f_number: 2.06 to 4.12
- half_field_deg: 46.45 to 32.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
9 elements and 5 aspheric surfaces. The focal length is 6 to 12.57 mm at f/2.06 to 4.12, with a half
field of 46.45 to 32.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.06 | 46.45 | 13.68 | 2.46 | 3.29 | 3.8 |
| 2 | 9.07 | 3.5 | 39.27 | 6.38 | 4.27 | 6.26 | 3.45 |
| 3 | 12.57 | 4.12 | 32.11 | 2.23 | 6.22 | 9.05 | 3.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.258 | 0.95 | 1.88202 / 37.2 | element 1, asphere |
| 2 | 6.566 | 5.77 | air | asphere |
| 3 | -19.525 | 0.6 | 1.497 / 81.5 | element 2 |
| 4 | 20.269 | 1.03 | air |  |
| 5 | 24.493 | 2.06 | 2.00069 / 25.5 | element 3 |
| 6 | -547.446 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 10.247 | 4.34 | 1.76802 / 49.2 | element 4, asphere |
| 9 | -41.304 | 2.51 | air | asphere |
| 10 | -32.219 | 0.4 | 1.90366 / 31.3 | element 5 |
| 11 | 7.557 | 4.11 | 1.497 / 81.5 | element 6 |
| 12 | -21.857 | 0.12 | air |  |
| 13 | 33.13 | 2.18 | 1.59282 / 68.6 | element 7 |
| 14 | -13.578 | d14 | air |  |
| 15 | -255.67 | 0.5 | 1.85135 / 40.1 | element 8 |
| 16 | 18.584 | d16 | air | asphere |
| 17 | 36.75 | 2.93 | 1.72916 / 54.7 | element 9 |
| 18 | -31.544 | d18 | air |  |
| 19 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.71 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.22721E-04 | 1.20429E-06 | -8.66153E-09 | 2.42431E-11 | 0 |
| 2 | -1.24102 | 1.85134E-04 | -6.1969E-07 | 5.26362E-08 | -6.70983E-10 | 2.05427E-12 |
| 8 | 0 | 7.91374E-07 | 2.32034E-06 | -4.76346E-08 | 2.49179E-09 | 0 |
| 9 | 0 | 2.35429E-04 | 3.52727E-06 | -1.07827E-07 | 6.3926E-09 | 0 |
| 16 | 0 | 1.5724E-04 | -1.16117E-06 | -3.93052E-11 | 1.65927E-09 | -5.36031E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.43 | mm | 0.0257 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.45 deg, position 1 | 6.31 | mm | 0.126 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.07 | mm | 0.0363 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.08 | mm | 0.0243 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.27 deg, position 2 | 7.42 | mm | 0.148 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 12.57 | mm | 0.0503 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.76 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.11 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.43241), `ih_2` (calculated 6.98795): the printed height
  is that without distortion.
