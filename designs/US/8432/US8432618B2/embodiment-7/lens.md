# Zoom lens, 11 elements, 4.75 to 82.696 mm, f/2.91 to 4.65

- lens: US8432618B2/embodiment-7
- source: US8432618B2
- example: Embodiment 7, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 82.696
- f_number: 2.91 to 4.65
- half_field_deg: 38.81 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.75 to 82.696 mm at f/2.91 to 4.65,
with a half field of 38.81 to 2.47 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7505 | 2.91065 | 38.8081 | 0.6 | 28.1468 | 5.9425 | 5.608 | 0.919595 |
| 2 | 30.0036 | 3.70618 | 6.8521 | 21.6792 | 4.3352 | 6.5548 | 13.3108 | 0.899086 |
| 3 | 82.6959 | 4.65217 | 2.4713 | 29.6743 | 2.1 | 20.8569 | 3.4829 | 0.895793 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.53261 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 34.01776 | 5.331 | 1.497 / 81.6 | element 2 |
| 3 | -403.8957 | 0.15 | air |  |
| 4 | 29.11513 | 3.4 | 1.72916 / 54.7 | element 3 |
| 5 | 70.83043 | d5 | air |  |
| 6 | 168.6911 | 1.4 | 1.8047 / 41 | element 4, asphere |
| 7 | 7.33612 | 4 | air | asphere |
| 8 | -33.00469 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 13.76154 | 0.8363 | air |  |
| 10 | 14.29715 | 2.1 | 1.92286 / 20.9 | element 6 |
| 11 | 194.0279 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 6.47544 | 2 | 1.497 / 81.6 | element 7 |
| 14 | 109.7792 | 2.6 | air |  |
| 15 | 13.86477 | 1.7 | 1.84924 / 23.1 | element 8, asphere |
| 16 | -19.65073 | 0.45 | 1.92286 / 20.9 | element 9 |
| 17 | 9.76275 | d17 | air |  |
| 18 | 16.28387 | 2.9 | 1.60602 / 57.4 | element 10, asphere |
| 19 | -14.64065 | 0.55 | 1.68893 / 31.2 | element 11 |
| 20 | -53.81416 | d20 | air |  |
| 21 | infinity | 0.9 | 1.51633 / 64 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.10386E-05 | -2.35652E-07 | -6.02768E-09 | 3.94995E-11 |
| 7 | 0 | 5.19819E-05 | -2.33845E-06 | 2.14138E-07 | -4.61514E-09 |
| 15 | 0 | -5.19122E-04 | -1.10512E-05 | -6.86645E-07 | 6.14679E-09 |
| 18 | 0 | -1.66174E-05 | 1.73547E-06 | -2.74789E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7505 | mm | 0.019 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.91976 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.8081 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 30.0036 | mm | 0.12 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8994 | mm | 0.015 | printed | TABLE-US-00020 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.8521 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 82.6959 | mm | 0.331 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.89713 | mm | 0.0413 | printed | TABLE-US-00020 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4713 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
