# Zoom lens, 8 elements, 39.341 to 144.956 mm, f/6.06 to 13.36

- lens: US7006302B2/example-1
- source: US7006302B2
- example: Example 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.341 to 144.956
- f_number: 6.06 to 13.36
- half_field_deg: 28.1 to 8.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image-formation lens,system and imaging system
using the same". It has 8 elements and 4 aspheric surfaces. The focal length is 39.341 to 144.956 mm
at f/6.06 to 13.36, with a half field of 28.1 to 8.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39.341 | 6.06 | 28.101 | 3 | 11.33 | 7.81 |
| 2 | 102.006 | 10.2 | 11.633 | 13.62 | 4.11 | 32.24 |
| 3 | 144.956 | 13.36 | 8.297 | 15.87 | 2.22 | 48.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.88 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 13.182 | 0.2 | air |  |
| 3 | 13.435 | 3.51 | 1.497 / 81.54 | element 2 |
| 4 | 126.489 | d4 | air |  |
| 5 | -17.625 | 0.9 | 1.7859 / 44.2 | element 3 |
| 6 | 11.758 | 2.84 | 1.62004 / 36.26 | element 4 |
| 7 | -15.495 | 0.9 | air |  |
| 8 | infinity | 3.55 | air | stop |
| 9 | infinity | 3.45 | air |  |
| 10 | -81.821 | 1.71 | 1.52542 / 55.78 | element 5, asphere |
| 11 | -48.483 | 2.37 | air | asphere |
| 12 | 27.481 | 3.85 | 1.48749 / 70.23 | element 6 |
| 13 | -21.524 | d13 | air |  |
| 14 | -11.581 | 2.19 | 1.52542 / 55.78 | element 7, asphere |
| 15 | -12.965 | 0.65 | air | asphere |
| 16 | -12.066 | 1.5 | 1.755 / 52.32 | element 8 |
| 17 | 309.603 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.67741E-04 | 8.94559E-07 | -1.35793E-08 | -6.37372E-10 |
| 11 | 0 | 2.58526E-04 | -1.09349E-06 | 7.95652E-08 | -1.49718E-09 |
| 14 | 0 | 4.06502E-04 | -7.36202E-06 | 6.46768E-08 | -9.84586E-11 |
| 15 | 0 | 2.4848E-04 | -5.57358E-06 | 2.92518E-08 | 2.76088E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.341 | mm | 0.157 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.101 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 102.006 | mm | 0.408 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.633 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 144.956 | mm | 0.58 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.297 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
