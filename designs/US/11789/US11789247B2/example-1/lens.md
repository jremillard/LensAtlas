# Zoom lens, 8 elements, 6 to 12.38 mm, f/2.88 to 5.05

- lens: US11789247B2/example-1
- source: US11789247B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 12.38
- f_number: 2.88 to 5.05
- half_field_deg: 46.45 to 32.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
8 elements and 5 aspheric surfaces. The focal length is 6 to 12.38 mm at f/2.88 to 5.05, with a half
field of 46.45 to 32.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.88 | 46.45 | 7.64 | 3.34 | 2.45 | 1.7 |
| 2 | 9.05 | 4.22 | 39.34 | 3.16 | 4.24 | 5.48 | 1.47 |
| 3 | 12.38 | 5.05 | 32.51 | 0.82 | 5.16 | 8.72 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.469 | 0.85 | 1.88202 / 37.2 | element 1, asphere |
| 2 | 5.27 | 5.12 | air | asphere |
| 3 | -13.042 | 0.55 | 1.51633 / 64.1 | element 2 |
| 4 | 15.996 | 2.2 | 2.001 / 29.1 | element 3 |
| 5 | -55.489 | d5 | air |  |
| 6 | infinity | 0.3 | air | stop |
| 7 | 5.724 | 2.34 | 1.85135 / 40.1 | element 4, asphere |
| 8 | 46.456 | 1.02 | air | asphere |
| 9 | 165.815 | 0.4 | 2.0033 / 28.3 | element 5 |
| 10 | 4.081 | 2.72 | 1.59282 / 68.6 | element 6 |
| 11 | -9.494 | d11 | air |  |
| 12 | -17.126 | 0.5 | 1.76802 / 49.2 | element 7 |
| 13 | -129.193 | d13 | air | asphere |
| 14 | 28.782 | 2.7 | 1.72916 / 54.7 | element 8 |
| 15 | -47.021 | d15 | air |  |
| 16 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.71 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.36439E-05 | 3.41103E-06 | -9.54119E-08 | 1.28048E-09 | -7.35758E-12 | 0 |
| 2 | -1.24102 | 5.48667E-04 | 1.16108E-05 | -1.97426E-07 | 3.70591E-09 | 9.34613E-11 | -4.05034E-12 |
| 7 | 0 | 1.64476E-04 | 3.78316E-05 | -2.00105E-06 | 2.94231E-07 | 0 | 0 |
| 8 | 0 | 1.08433E-03 | 7.32778E-05 | -5.20671E-06 | 9.5419E-07 | 0 | 0 |
| 13 | 0 | 3.19027E-04 | -4.58444E-06 | 1.72664E-07 | -4.28575E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.32 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.45 deg, position 1 | 6.31 | mm | 0.126 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.05 | mm | 0.0362 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 39.34 deg, position 2 | 7.42 | mm | 0.148 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 12.38 | mm | 0.0495 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.63 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.51 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.39378), `ih_2` (calculated 6.95746): the printed height
  is that without distortion.
