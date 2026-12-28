# Zoom lens, 5 elements, 5.77 to 22.2 mm, f/3.02 to 6

- lens: US7764444B2/example-8
- source: US7764444B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.77 to 22.2
- f_number: 3.02 to 6
- half_field_deg: 38.22 to 9.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens system and image pickup
apparatus using the same". It has 5 elements and 5 aspheric surfaces. The focal length is 5.77 to
22.2 mm at f/3.02 to 6, with a half field of 38.22 to 9.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.77 | 3.02 | 38.215 | 20.42 | 3.62 | 3.2 |
| 2 | 11 | 4.05 | 19.515 | 8.95 | 3.61 | 7.18 |
| 3 | 22.2 | 6 | 9.835 | 1.69 | 15.88 | 3.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.324 | 0.5 | 1.834 / 37.16 | element 1 |
| 2 | 5.628 | 1.42 | air | asphere |
| 3 | 11.062 | 2 | 2.00069 / 25.46 | element 2 |
| 4 | 100.197 | d4 | air |  |
| 5 | infinity | -0.51 | air | stop |
| 6 | 4.058 | 4.19 | 1.53113 / 55.3 | element 3, asphere |
| 7 | -7.954 | 0.1 | air |  |
| 8 | -9.435 | 0.7 | 2.00069 / 25.46 | element 4 |
| 9 | 48.207 | 0.46 | air | asphere |
| 10 | infinity | d10 | air |  |
| 11 | 34.528 | 2.44 | 1.53113 / 55.3 | element 5, asphere |
| 12 | 19.639 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.975 | 3.12809E-05 | 7.45185E-07 | -9.67384E-08 | 1.05534E-09 |
| 6 | -0.332 | 3.75509E-04 | 2.6162E-05 | 1.57443E-06 | -4.77563E-08 |
| 9 | 0 | 2.43963E-03 | 2.03393E-04 | -8.51602E-06 | 4.2964E-06 |
| 11 | 0 | 6.21311E-05 | -1.47297E-05 | 6.185E-07 | 0 |
| 12 | 0 | 4.22943E-04 | -9.20454E-05 | 7.23541E-06 | -2.27064E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.77 | mm | 0.0231 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.81 | mm | 0.0192 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.215 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.79 | mm | 0.0352 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.91 | mm | 0.0196 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 4.96205): printed BF 4.91 equals the table spaces at tele;
  the paraxial focus of the rounded data is 4.962.
