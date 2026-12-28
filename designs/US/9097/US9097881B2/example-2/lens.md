# Zoom lens, 12 elements, 10.3 to 29.1 mm, f/3.59 to 5.8

- lens: US9097881B2/example-2
- source: US9097881B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 3.59 to 5.8
- half_field_deg: 39.91 to 15.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus and method for
manufacturing zoom lens system". It has 12 elements and 3 aspheric surfaces. The focal length is
10.3 to 29.1 mm at f/3.59 to 5.8, with a half field of 39.91 to 15.81 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 10.3 | 3.59 | 39.91 | 23.30172 | 18.51046 |
| 2 | 17.3 | 4.33 | 25.64 | 9.51054 | 26.85868 |
| 3 | 29.1 | 5.8 | 15.81 | 1.28187 | 40.93132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.7269 | 1.3 | 1.851348 / 40.1 | element 1 |
| 2 | 9.4719 | 5.75 | air | asphere |
| 3 | 111.484 | 1 | 1.882997 / 40.76 | element 2 |
| 4 | 14.9963 | 1.95 | air |  |
| 5 | 22.309 | 2 | 1.84666 / 23.78 | element 3 |
| 6 | 33.1016 | 0.2 | air |  |
| 7 | 18.7069 | 2 | 1.80809 / 22.79 | element 4 |
| 8 | 43.2782 | d8 | air |  |
| 9 | 15.0616 | 0.8 | 1.83441 / 37.28 | element 5, asphere |
| 10 | 9.5077 | 2 | 1.729157 / 54.66 | element 6 |
| 11 | 32.9673 | 4.75728 | air |  |
| 12 | infinity | 1.85 | air | stop |
| 13 | 34.6096 | 1.55 | 1.48749 / 70.45 | element 7 |
| 14 | -34.6096 | 1.5 | air |  |
| 15 | 27.5396 | 1.85 | 1.6172 / 54.01 | element 8 |
| 16 | -19.796 | 1 | 1.755199 / 27.51 | element 9 |
| 17 | -77.6432 | 1.8 | air |  |
| 18 | -73.1879 | 0.8 | 1.8061 / 40.94 | element 10 |
| 19 | 14.151 | 1.3 | 1.6779 / 55.4 | element 11 |
| 20 | 36.2665 | 1.15 | air |  |
| 21 | -64.5797 | 1.15 | 1.73077 / 40.51 | element 12 |
| 22 | -30.4612 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5114 | 1.6354E-05 | 4.5866E-07 | -4.87E-09 | 3.8661E-11 |
| 9 | 0 | -2.1261E-05 | -1.6403E-07 | 0 | 0 |
| 22 | 3.0626 | 8.2358E-05 | 4.983E-07 | -3.2537E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.91 deg, position 1 | 8.22 | mm | 0.164 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.51 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.64 deg, position 2 | 8.22 | mm | 0.164 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.86 | mm | 0.107 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.81 deg, position 3 | 8.22 | mm | 0.164 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.93 | mm | 0.164 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, distance to the image.
