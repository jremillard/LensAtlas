# Zoom lens, 18 elements, 4.635 to 131.986 mm, f/2.91 to 5.74

- lens: US8339501B2/embodiment-3
- source: US8339501B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.635 to 131.986
- f_number: 2.91 to 5.74
- half_field_deg: 42.23 to 1.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 18 elements and 3 aspheric surfaces. The focal length is 4.635 to 131.986 mm at f/2.91 to
5.74, with a half field of 42.23 to 1.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d17 | d26 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6352 | 2.91051 | 42.227 | 0.4634 | 32.7163 | 3 | 8.3736 | 8.5621 | 0.895479 |
| 2 | 24.719 | 3.83626 | 8.9267 | 27.2351 | 7.0706 | 1.9555 | 13.4977 | 18.9262 | 0.909821 |
| 3 | 131.9861 | 5.7437 | 1.6814 | 46.0997 | 2.0016 | 0 | 37.6116 | 7.477 | 0.913062 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.045 | 1.25 | 1.84666 / 23.8 | element 1 |
| 2 | 58.964 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 58.964 | 3.017 | 1.48749 / 70.4 | element 3 |
| 4 | 365.268 | 0.15 | air |  |
| 5 | 70.63 | 2.855 | 1.497 / 81.6 | element 4 |
| 6 | -1906.808 | 0.15 | air |  |
| 7 | 40.294 | 2.418 | 1.60311 / 60.7 | element 5 |
| 8 | 86.003 | d8 | air |  |
| 9 | 7105.29 | 1.2 | 1.8047 / 41 | element 6, asphere |
| 10 | 7.622 | 4.766 | air | asphere |
| 11 | -21.52 | 0.7 | 1.8042 / 46.5 | element 7 |
| 12 | 23.998 | 0.01 | 1.56732 / 42.8 | element 8 |
| 13 | 23.998 | 1.239 | 1.94595 / 18 | element 9 |
| 14 | 69.277 | 0.15 | air |  |
| 15 | 20.267 | 1.423 | 1.92286 / 20.9 | element 10 |
| 16 | 84.531 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | infinity | 1.2 | air |  |
| 19 | 14.492 | 1.689 | 1.58332 / 59.1 | element 11, asphere |
| 20 | -56.292 | 4.115 | air |  |
| 21 | 21.104 | 1.468 | 1.60311 / 60.7 | element 12 |
| 22 | -29.322 | 0.01 | 1.56732 / 42.8 | element 13 |
| 23 | -29.322 | 0.7 | 1.8061 / 33.3 | element 14 |
| 24 | 14.101 | 0.717 | air |  |
| 25 | 208.735 | 1.385 | 1.497 / 81.6 | element 15 |
| 26 | -16.426 | d26 | air |  |
| 27 | 22.387 | 1.914 | 1.60311 / 60.7 | element 16 |
| 28 | -40.007 | 0.01 | 1.56732 / 42.8 | element 17 |
| 29 | -40.007 | 0.6 | 1.71736 / 29.5 | element 18 |
| 30 | -1568.875 | d30 | air |  |
| 31 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 9 | -1580270 | 2.32838E-04 | -4.96964E-06 | 7.39225E-08 | -7.11133E-10 | 2.94909E-12 | 1.76121E-15 | -2.81543E-17 |
| 10 | -0.00550006 | 2.23488E-04 | -1.14647E-07 | -1.47148E-07 | 7.89097E-09 | -1.45562E-10 | 1.95815E-13 | -4.69388E-17 |
| 19 | 0 | -7.27236E-05 | -7.85554E-08 | 1.0547E-08 | 1.71459E-10 | -2.50985E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6352 | mm | 0.0185 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89549 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.227 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 24.719 | mm | 0.0989 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.90991 | mm | 0.0124 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.9267 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 131.9861 | mm | 0.528 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.91436 | mm | 0.066 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.6814 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
