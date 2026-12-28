# Zoom lens, 8 elements, 18.45 to 43.1 mm, f/4.1 to 6.44

- lens: US12504608B2/example-4
- source: US12504608B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.45 to 43.1
- f_number: 4.1 to 6.44
- half_field_deg: 31.58 to 17.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus having the
same, and imaging system". It has 8 elements and 3 aspheric surfaces. The focal length is 18.45 to
43.1 mm at f/4.1 to 6.44, with a half field of 31.58 to 17.59 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 18.45 | 4.1 | 31.58 | 23.85 | 1.1 | 11.98 | 11.85 |
| 2 | 28.83 | 5.1 | 24.27 | 10.62 | 1.74 | 11.34 | 20.48 |
| 3 | 43.1 | 6.44 | 17.59 | 2.85 | 2.42 | 10.66 | 32.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -252.461 | 1.5 | 1.72916 / 54.1 | element 1 |
| 2 | 15.797 | 5.9 | air |  |
| 3 | 18 | 1.77 | 1.86966 / 20 | element 2 |
| 4 | 20.885 | d4 | air |  |
| 5 | 89.653 | 2.5 | 1.53775 / 74.7 | element 3 |
| 6 | -45.386 | 0.93 | air |  |
| 7 | 15.971 | 1.78 | 1.497 / 81.5 | element 4 |
| 8 | 47.272 | 4.06 | air |  |
| 9 | infinity | 3.42 | air | stop |
| 10 | 21.807 | 1.96 | 1.61881 / 63.9 | element 5, asphere |
| 11 | -69.019 | d11 | air |  |
| 12 | -46.391 | 0.69 | 1.84666 / 23.8 | element 6 |
| 13 | 40.56 | d13 | air |  |
| 14 | -62.649 | 1.8 | 1.52996 / 55.8 | element 7, asphere |
| 15 | 347.36 | 1.6 | air | asphere |
| 16 | -984.11 | 1.85 | 1.84666 / 23.8 | element 8 |
| 17 | -64.571 | d17 | air |  |
| 18 | infinity | 1.24 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -8.42933E-06 | 2.07057E-08 | -3.39997E-09 | 0 | 0 |
| 14 | 0 | -5.60602E-04 | 2.48288E-06 | -4.37242E-08 | 0 | 0 |
| 15 | 0 | -4.60981E-04 | 3.46057E-06 | -3.85721E-08 | 1.88701E-10 | -7.21451E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.45 | mm | 0.0738 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.47 | mm | 0.0539 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 28.83 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 22.09 | mm | 0.0884 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 43.1 | mm | 0.172 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 33.69 | mm | 0.135 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
