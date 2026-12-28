# Zoom lens, 9 elements, 6.09 to 17.8 mm, f/1.45 to 2.44

- lens: US9128275B2/example-3
- source: US9128275B2
- example: Example 3, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.09 to 17.8
- f_number: 1.45 to 2.44
- half_field_deg: 33.9 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Variable magnification optical system and
imaging apparatus". It has 9 elements and 2 aspheric surfaces. The focal length is 6.09 to 17.8 mm
at f/1.45 to 2.44, with a half field of 33.9 to 11.1 degrees. The table gives 3 positions.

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
| 1 | 6.09 | 1.45 | 33.9 | 20.85 | 8.55 | 1 |
| 2 | 12.19 | 1.9 | 16.2 | 4.91 | 4.36 | 5.19 |
| 3 | 17.8 | 2.44 | 11.1 | 2.43 | 0.5 | 9.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.5819 | 6.12 | 1.7725 / 49.6 | element 1 |
| 2 | 258.4465 | 1.79 | air |  |
| 3 | -385.0637 | 1.05 | 1.51742 / 52.43 | element 2 |
| 4 | 8.6965 | 5.74 | air |  |
| 5 | -22.3123 | 0.86 | 1.5927 / 35.31 | element 3 |
| 6 | 22.3123 | 0.77 | air |  |
| 7 | 17.9934 | 2.8 | 1.95906 / 17.47 | element 4 |
| 8 | 36.0751 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.6892 | 5.15 | 1.56867 / 58.27 | element 5, asphere |
| 11 | -19.8167 | 0.15 | air | asphere |
| 12 | 75.2262 | 0.8 | 1.738 / 32.26 | element 6 |
| 13 | 7.632 | 3.7 | 1.497 / 81.54 | element 7 |
| 14 | -21.8661 | 0.62 | air |  |
| 15 | -50.5326 | 1.01 | 1.738 / 32.26 | element 8 |
| 16 | 7.0025 | 0.58 | air |  |
| 17 | 8.6989 | 2.95 | 1.90366 / 31.32 | element 9 |
| 18 | -167.1435 | d18 | air |  |
| 19 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 6.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -0.16863 | 1.38442E-04 | -3.64273E-04 | 2.14069E-04 | -1.07462E-04 | 1.84832E-05 | 2.90869E-06 | -2.18967E-06 |
| 11 | 3.46706 | 1.40655E-04 | 1.29995E-04 | 1.95984E-05 | 2.9702E-05 | -3.21623E-05 | 7.68826E-06 | 7.36761E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 5.64154E-07 | -7.38077E-08 | -1.62232E-09 | 1.71311E-09 | -8.19774E-11 | -1.94415E-11 | 1.68518E-12 |
| 11 | -4.50691E-07 | 1.23593E-08 | 6.97463E-09 | 6.01839E-10 | -2.25918E-10 | 2.34512E-12 | 1.16817E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.09 | mm | 0.0244 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.19 | mm | 0.0488 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.49 | mm | 0.05 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.8 | mm | 0.0712 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 16.35 | mm | 0.0654 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- This prescription (Tables 1 to 3) is the patent's Example 1; the patent's Example 3 is Table 7.
