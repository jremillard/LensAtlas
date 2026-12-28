# Zoom lens, 8 elements, 4.659 to 10.337 mm, f/2.48 to 3.39

- lens: US8446520B2/embodiment-2
- source: US8446520B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.659 to 10.337
- f_number: 2.48 to 3.39
- half_field_deg: 48.61 to 24.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 4.659 to 10.337 mm at f/2.48 to 3.39,
with a half field of 48.61 to 24.31 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6594 | 2.48 | 48.6081 | 20.5602 | 4.6413 | 4.3469 | 2.5938 | 0.880111 |
| 2 | 6.9418 | 2.84 | 34.7387 | 8.4927 | 4.2277 | 5.5163 | 3.7647 | 0.883599 |
| 3 | 10.3371 | 3.39 | 24.3068 | 1.5 | 2.9 | 8.1536 | 5.0428 | 0.85886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 248.891 | 1.85 | 1.68966 / 53 | element 1 |
| 2 | 7.266 | 5.724 | air | asphere |
| 3 | 16.572 | 1.55 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 22.766 | d4 | air |  |
| 5 | 10.284 | 1.424 | 1.8047 / 41 | element 3, asphere |
| 6 | -43.928 | 0.699 | air |  |
| 7 | -59.566 | 0.8 | 1.8061 / 33.3 | element 4 |
| 8 | 11.223 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 10.087 | 2.65 | 1.68863 / 52.8 | element 5, asphere |
| 11 | -29.303 | 0.3 | air |  |
| 12 | 15.18 | 1.54 | 1.883 / 40.8 | element 6 |
| 13 | -10.531 | 0.4 | 1.72825 / 28.3 | element 7 |
| 14 | 6.046 | d14 | air |  |
| 15 | 11.5 | 2.3 | 1.51443 / 63.3 | element 8 |
| 16 | -116.955 | d16 | air | asphere |
| 17 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.90619 | 3.22023E-04 | -1.23588E-06 | 8.6436E-09 | -3.70529E-12 | 0 |
| 3 | 0 | -1.46549E-05 | 1.71224E-07 | 0 | 0 | 0 |
| 5 | -0.576319 | -5.22325E-06 | -4.56173E-06 | 4.04842E-07 | -1.50861E-08 | 0 |
| 10 | 0 | -3.51812E-04 | 1.11646E-05 | -1.26405E-06 | 4.22889E-08 | 0 |
| 16 | 0 | 9.2393E-05 | 2.18939E-05 | -2.29808E-06 | 9.53998E-08 | -1.47284E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6594 | mm | 0.0186 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88011 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.6081 deg, position 1 | 4.57 | mm | 0.0914 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 6.9418 | mm | 0.0278 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8836 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 34.7387 deg, position 2 | 4.57 | mm | 0.0914 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 10.3371 | mm | 0.0413 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.85886 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 24.3068 deg, position 3 | 4.57 | mm | 0.0914 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
