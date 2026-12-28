# Zoom lens, 11 elements, 4.753 to 82.693 mm, f/2.94 to 4.71

- lens: US8432618B2/embodiment-5
- source: US8432618B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.753 to 82.693
- f_number: 2.94 to 4.71
- half_field_deg: 38.79 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.753 to 82.693 mm at f/2.94 to
4.71, with a half field of 38.79 to 2.47 degrees. The table gives 3 positions.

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
| 1 | 4.7532 | 2.93828 | 38.7944 | 0.6 | 28.4227 | 5.2005 | 5.9666 | 0.916004 |
| 2 | 29.9851 | 3.85063 | 6.8488 | 21.4206 | 4.6155 | 5.9458 | 13.8026 | 0.856477 |
| 3 | 82.6927 | 4.70853 | 2.4712 | 29.6678 | 2.1 | 20.3876 | 3.8881 | 0.830184 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.47918 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 33.92561 | 5.331 | 1.497 / 81.6 | element 2 |
| 3 | -428.4516 | 0.15 | air |  |
| 4 | 28.97697 | 3.4 | 1.72916 / 54.7 | element 3 |
| 5 | 70.5163 | d5 | air |  |
| 6 | 110.3264 | 1.4 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 7.64334 | 4 | air | asphere |
| 8 | -26.94748 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 15.62717 | 0.9868 | air |  |
| 10 | 16.37548 | 2.1 | 1.92286 / 20.9 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 6.26581 | 2 | 1.48749 / 70.4 | element 7 |
| 14 | 104.0385 | 2.6 | air |  |
| 15 | 12.55302 | 1.7 | 1.80359 / 40.8 | element 8, asphere |
| 16 | -9.57525 | 0.45 | 1.90366 / 31.3 | element 9 |
| 17 | 9.59047 | d17 | air |  |
| 18 | 16.3446 | 2.9 | 1.60602 / 57.4 | element 10, asphere |
| 19 | -12.52151 | 0.55 | 1.68893 / 31.2 | element 11 |
| 20 | -57.95643 | d20 | air |  |
| 21 | infinity | 0.9 | 1.51633 / 64 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.92689E-05 | -4.58057E-07 | -5.97526E-09 | 4.33448E-11 |
| 7 | 0 | 9.1315E-05 | -1.44869E-06 | 1.99894E-07 | -4.3739E-09 |
| 15 | 0 | -5.59272E-04 | -1.19257E-05 | -8.8148E-07 | -9.43841E-10 |
| 18 | 0 | -1.94842E-05 | 2.0812E-06 | -3.30036E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7532 | mm | 0.019 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.91594 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.7944 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 29.9851 | mm | 0.12 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.85644 | mm | 0.015 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 82.6927 | mm | 0.331 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.83082 | mm | 0.0413 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
