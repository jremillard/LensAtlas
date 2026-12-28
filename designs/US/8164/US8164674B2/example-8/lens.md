# Zoom lens, 9 elements, 5.052 to 48.618 mm, f/3.46 to 6

- lens: US8164674B2/example-8
- source: US8164674B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.052 to 48.618
- f_number: 3.46 to 6
- half_field_deg: 40.35 to 4.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 9 elements and 9 aspheric surfaces. The focal
length is 5.052 to 48.618 mm at f/3.46 to 6, with a half field of 40.35 to 4.49 degrees. The table
gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.05222 | 3.45733 | 40.355 | 0.3 | 15.54135 | 3.12752 | 2.99646 | 0.38762 |
| 2 | 15.64959 | 5.46433 | 13.74 | 8.95746 | 7.00824 | 11.76251 | 2.58029 | 0.40968 |
| 3 | 48.61822 | 6 | 4.49 | 20.8311 | 1.14616 | 13.77409 | 1.67884 | 0.41724 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.6405 | 4.2 | 1.58913 / 61.14 | element 1 |
| 2 | -31.4271 | 0.1 | 1.63419 / 23.39 | element 2, asphere |
| 3 | -121.4819 | d3 | air | asphere |
| 4 | 466.277 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.2001 | 3.194 | air | asphere |
| 6 | -144.1358 | 1.7176 | 1.94595 / 17.98 | element 4 |
| 7 | -13.9448 | 0.7 | 1.7432 / 49.34 | element 5 |
| 8 | 135.0549 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 4.8621 | 2.6443 | 1.59201 / 67.02 | element 6, asphere |
| 11 | -21.2524 | 0.101 | air | asphere |
| 12 | 7.3526 | 1.7622 | 1.497 / 81.54 | element 7 |
| 13 | -6.1516 | 0.4187 | 1.62004 / 36.26 | element 8 |
| 14 | 3.4116 | d14 | air |  |
| 15 | 35.3139 | 4.0519 | 1.52542 / 55.78 | element 9, asphere |
| 16 | -9.9116 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.1816 | 2.4275E-05 | 1.5552E-07 | -1.2323E-09 | -5.5582E-14 | -1.5183E-14 |
| 3 | 0 | 8.1025E-06 | 5.073E-09 | -2.1711E-13 | -9.2625E-13 | 0 |
| 4 | 0 | -9.5505E-05 | 3.1085E-06 | -5.6103E-08 | -4.154E-12 | 4.9459E-12 |
| 5 | 0 | -1.143E-05 | 4.6127E-06 | 3.1134E-07 | 9.1662E-09 | -9.5412E-10 |
| 8 | 0 | -2.9611E-04 | -4.9393E-06 | -2.1103E-07 | 1.0337E-08 | -8.2485E-11 |
| 10 | 0 | -4.1069E-04 | -4.3482E-06 | 1.2134E-05 | -2.2848E-06 | 1.8506E-07 |
| 11 | 0 | 8.8913E-04 | 5.0547E-05 | 3.0961E-06 | -1.0022E-07 | 5.9925E-08 |
| 15 | 0 | -3.7979E-04 | 8.7055E-06 | 0 | 0 | 0 |
| 16 | 0 | -4.0106E-04 | 1.1291E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05222 | mm | 0.0202 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.47762 | mm | 0.0179 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.355 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 15.64959 | mm | 0.0626 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.08351 | mm | 0.0163 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.74 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 48.61822 | mm | 0.194 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.18962 | mm | 0.0243 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.49 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
