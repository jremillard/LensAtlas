# Projection lens, 19 elements, 8.526 mm, f/2.8

- lens: US9958652B2/example-1
- source: US9958652B2
- example: Example 1, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.526
- f_number: 2.8
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Imaging optical system, image projection optical system
and image projection apparatus". It has 19 elements with 6 aspheric surfaces. The focal length is
8.526 mm at f/2.8, with a half field of 59.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 840 from surface 1.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.06 | 3.5 | 1.812 / 25.4 |  |
| 2 | 29.873 | 4.08 | air |  |
| 3 | 50.099 | 3.2 | 1.585 / 59.4 | asphere |
| 4 | 11.754 | 29.15 | air | asphere |
| 5 | 171.502 | 2.5 | 1.854 / 23.8 |  |
| 6 | 18.717 | 6.5 | 1.597 / 67.7 |  |
| 7 | -15.196 | 0.71 | air |  |
| 8 | -12.58 | 1.2 | 1.854 / 23.8 |  |
| 9 | 71.081 | 7.4 | 1.597 / 67.7 |  |
| 10 | -18.79 | 0.5 | air |  |
| 11 | 88.475 | 9.9 | 1.44 / 94.9 |  |
| 12 | -27.447 | 11.08 | air |  |
| 13 | 79.526 | 6 | 1.933 / 18.9 |  |
| 14 | -302.586 | 5.72 | air |  |
| 15 | 24.245 | 6.5 | 1.816 / 22.8 |  |
| 16 | 39.811 | 19 | air |  |
| 17 | -26.429 | 1.5 | 1.518 / 64.1 |  |
| 18 | 96.107 | 9.23 | air |  |
| 19 | -165.929 | 3 | 1.533 / 55.9 | asphere |
| 20 | 47.946 | 8.82 | air | asphere |
| 21 | -114.334 | 8 | 1.854 / 23.8 |  |
| 22 | -27.741 | 6.44 | air |  |
| 23 | 27.428 | 6.6 | 1.776 / 49.6 |  |
| 24 | 149.004 | 16.41 | air |  |
| 25 | infinity | 8.17 | air | stop |
| 26 | -22.711 | 2 | 1.812 / 25.4 |  |
| 27 | 148.918 | 4.2 | 1.591 / 61.1 |  |
| 28 | -21.08 | 1.99 | air |  |
| 29 | -14.972 | 1.5 | 1.725 / 34.7 |  |
| 30 | 24.868 | 8 | 1.597 / 67.7 |  |
| 31 | -28.885 | 0.5 | air |  |
| 32 | 58.989 | 9.5 | 1.597 / 67.7 |  |
| 33 | -33.059 | 1 | air |  |
| 34 | -91.762 | 6.2 | 1.585 / 59.4 | asphere |
| 35 | -32.811 | 2 | air | asphere |
| 36 | infinity | 35 | 1.518 / 64.1 | plane plate |
| 37 | infinity | 2 | air |  |
| 38 | infinity | 17.7 | 1.812 / 25.4 | plane plate |
| 39 | infinity | 2.61 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.5486E-05 | -6.0617E-08 | 1.3329E-10 | -2.2141E-13 | 1.7953E-16 | -2.2947E-20 | -1.6731E-22 |
| 4 | -0.97988 | -8.0222E-06 | 2.8739E-07 | -1.2886E-09 | 4.1206E-12 | -2.3948E-14 | 6.5846E-17 | -6.0175E-20 |
| 19 | 0 | 4.7865E-05 | 4.2783E-08 | -1.2621E-09 | -4.5693E-12 | 9.3387E-14 | -3.9802E-16 | 5.8023E-19 |
| 20 | 0 | 7.2795E-05 | -3.6637E-07 | 1.4148E-09 | -1.2826E-11 | 9.0306E-14 | -3.0403E-16 | 3.9255E-19 |
| 34 | 0 | -2.1241E-05 | -2.951E-08 | 1.4739E-10 | -3.6384E-13 | 1.2335E-15 | 1.9887E-18 | -7.2994E-21 |
| 35 | 0 | -8.9198E-06 | -1.4234E-08 | 1.8868E-11 | 5.6434E-13 | -3.1217E-15 | 9.9719E-18 | -1.067E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.526 | mm | 0.0341 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
