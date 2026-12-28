# Zoom lens, 9 elements, 5.9 to 17.23 mm, f/1.45 to 2.38

- lens: US9128275B2/table-7
- source: US9128275B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 17.23
- f_number: 1.45 to 2.38
- half_field_deg: 34.6 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Variable magnification optical system and
imaging apparatus". It has 9 elements and 2 aspheric surfaces. The focal length is 5.9 to 17.23 mm
at f/1.45 to 2.38, with a half field of 34.6 to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d9 | d18 |
|---|---|---|---|---|---|---|
| 1 | 5.9 | 1.45 | 34.6 | 20.83 | 8.49 | 1 |
| 2 | 11.8 | 1.93 | 16.8 | 4.63 | 4.33 | 5.16 |
| 3 | 17.23 | 2.38 | 11.5 | 2.04 | 0.49 | 9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.6409 | 7.04 | 1.6968 / 55.53 | element 1 |
| 2 | 212.762 | 1.19 | air |  |
| 3 | 519.1309 | 2 | 1.51633 / 64.14 | element 2 |
| 4 | 8.2533 | 5.52 | air |  |
| 5 | -25.7871 | 0.8 | 1.72 / 50.23 | element 3 |
| 6 | 17.7553 | 0.5 | air |  |
| 7 | 16.3399 | 3.46 | 1.90366 / 31.32 | element 4 |
| 8 | 69.9385 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 9.4874 | 4.79 | 1.58913 / 61.14 | element 5, asphere |
| 11 | -19.8761 | 0.32 | air | asphere |
| 12 | 85.857 | 1.06 | 1.738 / 32.26 | element 6 |
| 13 | 7.7097 | 4.9 | 1.497 / 81.54 | element 7 |
| 14 | -19.113 | 0.5 | air |  |
| 15 | -52.4482 | 0.8 | 1.72047 / 34.71 | element 8 |
| 16 | 7.1234 | 0.54 | air |  |
| 17 | 8.5809 | 2.98 | 1.85026 / 32.27 | element 9 |
| 18 | -91.8921 | d18 | air |  |
| 19 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 5.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -0.087097 | 1.56144E-04 | -3.67771E-04 | 2.1425E-04 | -1.07333E-04 | 1.85016E-05 | 2.90973E-06 | -2.19005E-06 |
| 11 | 3.52718 | 9.3156E-05 | 1.27067E-04 | 1.91394E-05 | 2.96199E-05 | -3.21698E-05 | 7.68809E-06 | 7.36796E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 5.64027E-07 | -7.3832E-08 | -1.62383E-09 | 1.71301E-09 | -8.1902E-11 | -1.944E-11 | 1.68521E-12 |
| 11 | -4.50673E-07 | 1.23594E-08 | 6.97425E-09 | 6.01222E-10 | -2.25832E-10 | 2.34146E-12 | 1.16898E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.86 | mm | 0.0314 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 11.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.03 | mm | 0.0481 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 17.23 | mm | 0.0689 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.86 | mm | 0.0634 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
