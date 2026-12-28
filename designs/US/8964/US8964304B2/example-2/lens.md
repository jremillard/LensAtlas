# Zoom lens, 7 elements, 4.87 to 48.5 mm, f/3.55 to 5.79

- lens: US8964304B2/example-2
- source: US8964304B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.87 to 48.5
- f_number: 3.55 to 5.79
- half_field_deg: 34.39 to 4.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 7 elements and 6 aspheric surfaces. The focal length is 4.87 to 48.5 mm at
f/3.55 to 5.79, with a half field of 34.39 to 4.57 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.87 | 3.55 | 34.39 | 1.33 | 20.02 | 6.14 | 3.22 |
| 2 | 7.34 | 3.87 | 27.83 | 3.01 | 11.9 | 5.47 | 5.64 |
| 3 | 22.2 | 5.02 | 9.9 | 16.23 | 3.32 | 7.32 | 9.71 |
| 4 | 48.5 | 5.79 | 4.57 | 25.34 | 0.95 | 14.98 | 5.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.563 | 3.31 | 1.7725 / 49.6 | element 1 |
| 2 | -46.732 | 0.7 | 2.00069 / 25.5 | element 2 |
| 3 | -693.658 | d3 | air |  |
| 4 | -47.006 | 1.2 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.122 | 1.7 | air | asphere |
| 6 | 8.701 | 1.87 | 2.14352 / 17.8 | element 4 |
| 7 | 14.029 | d7 | air |  |
| 8 | 5.53 | 1.89 | 1.58313 / 59.4 | element 5, asphere |
| 9 | -16.775 | 0.85 | air | asphere |
| 10 | 6.26 | 0.85 | 2.10205 / 16.8 | element 6 |
| 11 | 3.998 | 0.6 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 14.9 | 1.4 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -451.928 | d14 | air | asphere |
| 15 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 0 | 0 | 0 | 6.26238E-08 | -1.22122E-08 | 1.7906E-10 | 0 |
| 5 | -0.501501 | -2.42927E-04 | 1.35924E-04 | -1.15312E-04 | 1.4913E-05 | 1.00441E-07 | -2.64612E-08 | 4.87087E-10 |
| 8 | -0.814626 | 0 | -3.88658E-04 | 0 | -2.01115E-05 | 2.06505E-06 | -1.2285E-06 | 0 |
| 9 | 0 | 0 | -7.58286E-05 | 0 | 1.5686E-05 | -1.2084E-05 | 0 | 0 |
| 13 | -5.86588 | -2.02877E-04 | -2.92829E-05 | 0 | 5.70356E-07 | -5.02333E-08 | 0 | 0 |
| 14 | 0 | 0 | -3.17846E-04 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.87 | mm | 0.0195 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.26 | mm | 0.017 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 7.34 | mm | 0.0294 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.68 | mm | 0.0267 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.75 | mm | 0.043 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 48.5 | mm | 0.194 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.81 | mm | 0.0272 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
