# Zoom lens, 13 elements, 4.649 to 70.5 mm, f/3.39 to 6.1

- lens: US8379114B2/embodiment-5
- source: US8379114B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.649 to 70.5
- f_number: 3.39 to 6.1
- half_field_deg: 42.28 to 3.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 13 elements and 7 aspheric surfaces. The focal length is 4.649 to 70.5 mm at f/3.39 to 6.1,
with a half field of 42.28 to 3.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6485 | 3.38965 | 42.2782 | 0.3 | 18.9958 | 2.4533 | 6.477 | 0.478711 |
| 2 | 18.5973 | 5.06465 | 11.6312 | 11.6054 | 5.591 | 10.9617 | 4.8085 | 0.517355 |
| 3 | 70.5004 | 6.10061 | 3.1412 | 23.51 | 0.9017 | 12.4382 | 9.8349 | 0.46292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.4488 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 32.0308 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 32.0308 | 2.6958 | 1.497 / 81.6 | element 3 |
| 4 | -97.4045 | 0.15 | air |  |
| 5 | 23.5118 | 1.5214 | 1.72916 / 54.7 | element 4 |
| 6 | 51.1292 | d6 | air |  |
| 7 | 29.6864 | 0.3 | 1.84973 / 40.6 | element 5, asphere |
| 8 | 5.3417 | 3.7713 | air | asphere |
| 9 | -8.0411 | 0.3 | 1.713 / 53.9 | element 6 |
| 10 | -1265.8373 | 0.15 | air |  |
| 11 | 25.7744 | 1.1989 | 1.94595 / 18 | element 7 |
| 12 | -39.4419 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 5.0826 | 3.0178 | 1.51845 / 70 | element 8, asphere |
| 15 | -16.9264 | 0.3741 | air |  |
| 16 | 56.2589 | 1.3676 | 1.6968 / 55.5 | element 9 |
| 17 | -8.6829 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -8.6829 | 0.4 | 1.684 / 31.3 | element 11 |
| 19 | 12.0996 | d19 | air | asphere |
| 20 | 24.9543 | 0.5 | 1.84973 / 40.6 | element 12 |
| 21 | 10.3306 | d21 | air | asphere |
| 22 | 9.8052 | 2.0525 | 1.51845 / 70 | element 13, asphere |
| 23 | 148.408 | 2.176 | air | asphere |
| 24 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.72513E-04 | 6.87473E-06 | -9.75804E-08 | -1.15455E-10 | 0 |
| 8 | 0 | -2.93125E-04 | -1.17933E-05 | 1.18518E-06 | -3.01318E-08 | 0 |
| 14 | 0 | -3.63811E-04 | -1.60178E-05 | 7.88634E-08 | -4.79116E-08 | 0 |
| 19 | 0 | 1.84153E-03 | 7.85211E-05 | 2.94963E-07 | 4.92755E-07 | 0 |
| 21 | 0 | 5.84721E-06 | 1.04792E-05 | -1.02352E-06 | 3.69061E-08 | 0 |
| 22 | 0 | -4.66373E-04 | 3.73697E-05 | -2.11059E-06 | 7.56353E-08 | -1.97886E-09 |
| 23 | 0 | -8.17898E-04 | 4.11654E-05 | -1.45941E-06 | -2.94317E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6485 | mm | 0.0186 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.47867 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.2782 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 18.5973 | mm | 0.0744 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51734 | mm | 0.0093 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.6312 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 70.5004 | mm | 0.282 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.46373 | mm | 0.0353 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.1412 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
