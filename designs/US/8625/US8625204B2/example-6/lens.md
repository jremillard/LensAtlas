# Zoom lens, 6 elements, 4.42 to 29.5 mm, f/3.22 to 7.29

- lens: US8625204B2/example-6
- source: US8625204B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.42 to 29.5
- f_number: 3.22 to 7.29
- half_field_deg: 37.03 to 7.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the zoom lens". It has 6 elements and 8 aspheric surfaces. The focal length is 4.42 to
29.5 mm at f/3.22 to 7.29, with a half field of 37.03 to 7.48 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.42 | 3.22 | 37.03 | 0.6 | 18.9 | 2.83 | 4.51 |
| 2 | 8.82 | 4.31 | 23.72 | 4.2 | 8.35 | 2.83 | 8.29 |
| 3 | 29.5 | 7.29 | 7.48 | 23.01 | 1.2 | 6.35 | 17.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.655 | 1.4 | 1.48749 / 70.2 | element 1 |
| 2 | -145.547 | d2 | air |  |
| 3 | 1126.705 | 0.7 | 1.76802 / 49.2 | element 2, asphere |
| 4 | 4.678 | 2.3 | air | asphere |
| 5 | 9.872 | 1.5 | 2.00178 / 19.3 | element 3, asphere |
| 6 | 15.269 | d6 | air | asphere |
| 7 | infinity | -0.5 | air | stop |
| 8 | 4.34 | 1.8 | 1.55332 / 71.7 | element 4, asphere |
| 9 | -23.688 | 1 | air | asphere |
| 10 | 9.308 | 0.5 | 2.00178 / 19.3 | element 5, asphere |
| 11 | 4.843 | 0.6 | air | asphere |
| 12 | infinity | d12 | air |  |
| 13 | 89.566 | 0.6 | 1.84666 / 23.9 | element 6 |
| 14 | -27.475 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 16 | infinity | 2.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 25254.8 | -1.2659E-04 | 0 | 0 |
| 4 | -0.641412 | 6.67205E-05 | 8.38319E-06 | -2.12522E-07 |
| 5 | 1.59032 | -7.16273E-04 | 0 | 0 |
| 6 | -2.17489 | -6.21677E-04 | 4.26433E-06 | 3.17809E-08 |
| 8 | -0.626431 | 5.61436E-04 | 4.66623E-05 | 1.40195E-06 |
| 9 | -17.6634 | 7.84352E-04 | 0 | 0 |
| 10 | -1.40066 | -7.19348E-04 | 0 | 0 |
| 11 | -1.82931 | 1.85429E-03 | 1.18881E-04 | 1.4933E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.34 | mm | 0.00936 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.03 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 8.82 | mm | 0.0353 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.34 | mm | 0.00936 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.72 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 29.5 | mm | 0.118 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.34 | mm | 0.0148 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.48 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.89977), `ih_2` (calculated 3.80035): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 2.31895): printed BF 2.34, the rounded table spaces give
  2.319.
