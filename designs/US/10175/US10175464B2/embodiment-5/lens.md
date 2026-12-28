# Zoom lens, 10 elements, 15.35 to 44.16 mm, f/3.58 to 6.44

- lens: US10175464B2/embodiment-5
- source: US10175464B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.35 to 44.16
- f_number: 3.58 to 6.44
- half_field_deg: 41.66 to 17.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 6 aspheric surfaces. The focal length is 15.35 to 44.16
mm at f/3.58 to 6.44, with a half field of 41.66 to 17.19 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 15.35 | 3.58 | 41.66 | 24.82 | 1.5 | 6.86 | 3.86 |
| 2 | 30 | 5.01 | 24.48 | 6.86 | 2.69 | 5.68 | 16.28 |
| 3 | 44.16 | 6.44 | 17.19 | 1 | 3.28 | 5.08 | 28.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.694 | 1.5 | 1.804 / 46.6 | element 1 |
| 2 | 11.521 | 8.41 | air |  |
| 3 | 202.243 | 2 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 54.898 | 0.21 | air | asphere |
| 5 | 71.414 | 1.82 | 1.92286 / 18.9 | element 3 |
| 6 | 515.12 | d6 | air |  |
| 7 | 269.41 | 1.41 | 1.48749 / 70.2 | element 4 |
| 8 | -52.547 | 1 | air |  |
| 9 | 11.681 | 3.21 | 1.734 / 51.5 | element 5 |
| 10 | -357.954 | 0.93 | 1.85478 / 24.8 | element 6 |
| 11 | 27.781 | 1.17 | air |  |
| 12 | infinity | 2.23 | air | stop |
| 13 | -303.652 | 1.57 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -25.134 | d14 | air | asphere |
| 15 | 31.792 | 0.7 | 2.001 / 29.1 | element 8 |
| 16 | 16.314 | d16 | air |  |
| 17 | -25.252 | 1.3 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -56.591 | d18 | air | asphere |
| 19 | -81.816 | 3.8 | 1.62041 / 60.3 | element 10 |
| 20 | -27.464 | 0.2 | air |  |
| 21 | infinity | 10.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -5.18235E-05 | 2.59824E-07 | -5.12267E-09 | 7.28702E-11 | -3.53815E-13 |
| 4 | 0 | -9.18491E-05 | 1.75955E-07 | -5.05559E-09 | 6.52891E-11 | -3.68547E-13 |
| 13 | 0 | -8.22096E-05 | 8.55696E-07 | 3.39182E-07 | -4.95845E-09 | 0 |
| 14 | 0 | 1.08887E-04 | 2.76023E-06 | 2.93647E-07 | -3.3992E-09 | 0 |
| 17 | 0 | -2.32376E-05 | 1.1876E-05 | -8.09522E-07 | 2.07725E-08 | -1.96508E-10 |
| 18 | 0 | 3.41849E-05 | 7.53887E-06 | -4.46254E-07 | 9.60426E-09 | -7.42587E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.35 | mm | 0.0614 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 10.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 10.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 44.16 | mm | 0.177 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 10.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
