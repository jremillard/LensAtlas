# Zoom lens, 10 elements, 5.1 to 17.78 mm, f/3.57 to 5.08

- lens: US7599125B2/example-5
- source: US7599125B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 17.78
- f_number: 3.57 to 5.08
- half_field_deg: 41.35 to 11.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having wide angle zoom
lens system". It has 10 elements and 7 aspheric surfaces. The focal length is 5.1 to 17.78 mm at
f/3.57 to 5.08, with a half field of 41.35 to 11.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.57 | 41.35 | 0.6 | 8.78 | 8.14 | 2.84 | 3.21 |
| 2 | 9.86 | 4.63 | 20.53 | 5.91 | 3.48 | 5.22 | 6.07 | 2.91 |
| 3 | 17.78 | 5.08 | 11.85 | 8.77 | 0.6 | 1 | 10.3 | 2.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4090.718 | 0.6 | 2.00069 / 25.46 | element 1 |
| 2 | 10.22 | 2.18 | air |  |
| 3 | infinity | 8 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 28.231 | 2.68 | 1.77377 / 47.17 | element 2, asphere |
| 6 | -12.688 | d6 | air | asphere |
| 7 | -17.66 | 0.7 | 1.7432 / 49.34 | element 3, asphere |
| 8 | 75.241 | 0.66 | air | asphere |
| 9 | -20.564 | 1.74 | 1.92286 / 20.88 | element 4 |
| 10 | -8.639 | 0.6 | 1.883 / 40.76 | element 5 |
| 11 | -79.785 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.679 | 2.33 | 1.497 / 81.54 | element 6, asphere |
| 14 | -15.798 | 0.2 | air | asphere |
| 15 | 26.079 | 3.17 | 1.497 / 81.54 | element 7 |
| 16 | -13.348 | 0.2 | air |  |
| 17 | 9.368 | 2.01 | 1.48749 / 70.23 | element 8 |
| 18 | -53.174 | 0.58 | 2.0033 / 28.27 | element 9 |
| 19 | 4.54 | d19 | air |  |
| 20 | 16.212 | 2 | 1.52542 / 55.78 | element 10 |
| 21 | -24.034 | d21 | air | asphere |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.0183E-05 | -4.04209E-06 | 2.57001E-07 | -6.20762E-09 |
| 6 | 0 | 6.94081E-05 | -2.4152E-06 | 1.79959E-07 | -4.73227E-09 |
| 7 | 0 | -2.09918E-04 | 2.14206E-05 | 1.48613E-07 | -2.78467E-08 |
| 8 | 0 | -3.21276E-04 | 2.35826E-05 | 1.05063E-06 | -7.39184E-08 |
| 13 | 0 | -5.18096E-04 | -2.66694E-05 | 2.90343E-06 | -1.36413E-07 |
| 14 | 0 | 3.10456E-04 | -3.23413E-05 | 3.27647E-06 | -1.40801E-07 |
| 21 | 0 | 9.23474E-05 | -2.94633E-05 | 1.62604E-06 | -3.13129E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.74 | mm | 0.019 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.35 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.86 | mm | 0.0394 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.44 | mm | 0.0178 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 17.78 | mm | 0.0711 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.44 | mm | 0.0178 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_2` (calculated 4.41626), `bf_3` (calculated 4.41603): printed BF is the
  sum of the printed spacings (plates t/n); paraxial focus differs by about 0.02-0.03.
