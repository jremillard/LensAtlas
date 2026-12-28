# Zoom lens, 12 elements, 7.2 to 13.6 mm, f/3.55 to 4.76

- lens: US9989742B2/table-11
- source: US9989742B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 13.6
- f_number: 3.55 to 4.76
- half_field_deg: 48.49 to 30.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging device, and method for
manufacturing the optical system". It has 12 elements and 3 aspheric surfaces. The focal length is
7.2 to 13.6 mm at f/3.55 to 4.76, with a half field of 48.49 to 30.05 degrees. The table gives 3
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.55 | 48.495 | 2.003 | 16.478 | 5.416 | 8.177 | 2.178177 |
| 2 | 9.2 | 3.93 | 40.65 | 6.774 | 9.353 | 5.079 | 10.868 | 2.178191 |
| 3 | 13.6 | 4.76 | 30.045 | 9.923 | 1.6 | 4.001 | 16.551 | 2.177599 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.4129 | 6.5983 | 1.5168 / 63.88 | element 1 |
| 2 | 32.2463 | d2 | air |  |
| 3 | 21.3416 | 1.6 | 1.69412 / 53.35 | element 2 |
| 4 | 9.1366 | 8.51 | air | asphere |
| 5 | -101.6596 | 1 | 1.77387 / 47.25 | element 3 |
| 6 | 13.7116 | 4.1 | air | asphere |
| 7 | 42.4699 | 1 | 1.49782 / 82.57 | element 4 |
| 8 | 14.6837 | 3.55 | 1.834 / 37.18 | element 5 |
| 9 | 108.9141 | d9 | air |  |
| 10 | 72.2919 | 1.35 | 1.58144 / 40.98 | element 6 |
| 11 | -43.039 | d11 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 14.4857 | 2 | 1.49782 / 82.57 | element 7 |
| 14 | -14.0908 | 0.8 | 1.744 / 44.8 | element 8 |
| 15 | 33.6293 | 1.33 | air |  |
| 16 | 12.9152 | 0.8 | 1.85026 / 32.35 | element 9 |
| 17 | 10.0596 | 3.15 | 1.5168 / 63.88 | element 10 |
| 18 | -23.5021 | 4.44 | air |  |
| 19 | 78.982 | 4 | 1.49782 / 82.57 | element 11 |
| 20 | -8.9039 | 1 | 1.77387 / 47.25 | element 12 |
| 21 | -50.0522 | d21 | air | asphere |
| 22 | infinity | 2.79 | 1.5168 / 64.11 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.1413 | 2.71136E-04 | -1.43827E-06 | 1.29997E-08 | -7.11747E-11 |
| 6 | -5.2267 | 2.90451E-04 | -1.49834E-06 | 1.79993E-08 | -6.44088E-11 |
| 21 | -0.2452 | 1.63105E-04 | 9.568E-07 | 5.9125E-09 | 3.58088E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.178 | mm | 0.00871 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.495 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 9.2 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.178 | mm | 0.00871 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 40.65 deg, position 2 | 8 | mm | 0.16 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 13.6 | mm | 0.0544 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.178 | mm | 0.00871 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 30.045 deg, position 3 | 8 | mm | 0.16 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
