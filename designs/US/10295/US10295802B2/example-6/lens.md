# Zoom lens, 13 elements, 3.88 to 54.911 mm, f/1.53 to 3.62

- lens: US10295802B2/example-6
- source: US10295802B2
- example: Example 6, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.88 to 54.911
- f_number: 1.53 to 3.62
- half_field_deg: 47.1 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system and image pickup apparatus
using the same". It has 13 elements and 8 aspheric surfaces. The focal length is 3.88 to 54.911 mm
at f/1.53 to 3.62, with a half field of 47.1 to 4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.88 | 1.535 | 47.1 | 0.652 | 39.284 | 24.209 | 1.8 | 3.3 | 3.502108 |
| 2 | 13.9 | 2.448 | 15.35 | 21.73 | 18.206 | 8.359 | 6.158 | 14.792 | 3.503722 |
| 3 | 54.911 | 3.615 | 4 | 38.666 | 1.27 | 1.2 | 18.49 | 9.619 | 3.504938 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.259 | 1.4 | 1.8 / 29.84 | element 1 |
| 2 | 34.197 | 8.7 | 1.497 / 81.54 | element 2 |
| 3 | 1460.498 | 0.142 | air |  |
| 4 | 44.219 | 5.35 | 1.883 / 40.76 | element 3 |
| 5 | 512.943 | d5 | air |  |
| 6 | 2423.461 | 0.8 | 1.755 / 52.32 | element 4 |
| 7 | 10.943 | 6.466 | air |  |
| 8 | -60.609 | 0.8 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 15.318 | 3.626 | air | asphere |
| 10 | 46.981 | 2.85 | 2.00069 / 25.46 | element 6 |
| 11 | -60.777 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 17.473 | 4.255 | 1.8061 / 40.88 | element 7, asphere |
| 14 | 5183.259 | 4.168 | air | asphere |
| 15 | 24.073 | 1.156 | 1.85478 / 24.8 | element 8 |
| 16 | 9.05 | 5.689 | 1.497 / 81.54 | element 9 |
| 17 | -38.695 | d17 | air |  |
| 18 | -39.794 | 1.38 | 1.51633 / 64.14 | element 10, asphere |
| 19 | 10.215 | d19 | air | asphere |
| 20 | 10.888 | 5 | 1.59201 / 67.02 | element 11, asphere |
| 21 | -34.693 | 0.7 | air | asphere |
| 22 | 84.518 | 0.679 | 1.91082 / 35.25 | element 12 |
| 23 | 8.6 | 5.937 | 1.59282 / 68.63 | element 13 |
| 24 | -17 | 1.223 | air |  |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 2.4982E-04 | -6.3097E-06 | 7.4826E-08 | -4.8887E-10 | 1.309E-12 |
| 9 | 0 | 1.1296E-04 | -6.5158E-06 | 7.8796E-08 | -5.1308E-10 | 1.3875E-12 |
| 13 | 0 | -1.3869E-05 | 3.6314E-08 | -1.0447E-09 | 1.2984E-11 | -1.9446E-13 |
| 14 | 0 | 1.5375E-05 | -1.8471E-08 | 7.7633E-10 | -1.957E-11 | -4.4054E-14 |
| 18 | 0 | 3.8084E-04 | -1.1061E-05 | 1.5509E-07 | -5.1645E-10 | -8.3679E-12 |
| 19 | 0 | 3.7263E-04 | -1.0803E-05 | 4.6473E-08 | 2.7164E-09 | -4.6246E-11 |
| 20 | 0 | -8.0337E-06 | -9.6749E-07 | -3.495E-08 | 1.1473E-09 | -1.674E-11 |
| 21 | 0 | 2.2738E-04 | -4.8854E-06 | 8.1344E-08 | -1.0966E-09 | 8.6599E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.88 | mm | 0.0155 | printed | TABLE-US-00015 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.1 deg, position 1 | 3.9 | mm | 0.078 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 13.9 | mm | 0.0556 | printed | TABLE-US-00015 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 54.911 | mm | 0.22 | printed | TABLE-US-00015 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
