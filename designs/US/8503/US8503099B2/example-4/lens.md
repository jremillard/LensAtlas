# Zoom lens, 11 elements, 6.49 to 18.35 mm, f/3.48 to 4.44

- lens: US8503099B2/example-4
- source: US8503099B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 18.35
- f_number: 3.48 to 4.44
- half_field_deg: 31.71 to 11.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 6.49 to 18.35 mm at f/3.48 to
4.44, with a half field of 31.71 to 11.26 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | 3.48 | 31.715 | 1.3281 | 7.0747 | 4.7632 | 4.6997 | 0.59989 |
| 2 | 12.42 | 4.07 | 16.6 | 5.1578 | 3.245 | 2.4074 | 7.0555 | 0.599991 |
| 3 | 18.35 | 4.44 | 11.26 | 7.2028 | 1.2 | 1.2377 | 8.2252 | 0.600044 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.3816 | 0.85 | 1.94595 / 17.98 | element 1 |
| 2 | 10.998 | 2.45 | air |  |
| 3 | infinity | 9 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 14.0983 | 2.6 | 1.77377 / 47.18 | element 2, asphere |
| 6 | -26.4642 | d6 | air |  |
| 7 | -64.221 | 0.9 | 1.8208 / 42.71 | element 3 |
| 8 | 9.3699 | 1.4 | air | asphere |
| 9 | -12.3854 | 0.8 | 1.816 / 46.62 | element 4 |
| 10 | 10.6993 | 1.35 | 1.94595 / 17.98 | element 5 |
| 11 | -299.4574 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 7.7797 | 1.45 | 1.68863 / 52.85 | element 6, asphere |
| 14 | -22.4777 | 0.2 | air |  |
| 15 | 14.8768 | 1.9 | 1.64 / 60.09 | element 7 |
| 16 | -4.8081 | 0.8 | 1.83481 / 42.71 | element 8 |
| 17 | 9.2275 | d17 | air |  |
| 18 | 9.831 | 2.15 | 1.58913 / 61.16 | element 9 |
| 19 | -11.1803 | 0.1 | air | asphere |
| 20 | 7.11 | 2.15 | 1.48749 / 70.23 | element 10 |
| 21 | -13.1759 | 0.8 | 1.79504 / 28.69 | element 11 |
| 22 | 6.0262 | d22 | air |  |
| 23 | infinity | 0.65 | 1.54437 / 70.51 |  |
| 24 | infinity | 1.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -2.5628 | 5.9061E-05 | -4.288E-07 | 6.8266E-10 | 2.156E-11 |
| 8 | -10 | 1.4768E-03 | -4.297E-05 | 3.4527E-07 | 8.8838E-08 |
| 13 | -0.5521 | 4.1008E-05 | 2.5708E-05 | -2.5079E-06 | 1.8686E-07 |
| 19 | -10 | -4.8117E-04 | 3.5584E-05 | -1.1993E-06 | 1.2638E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5997 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.42 | mm | 0.0497 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5997 | mm | 0.00621 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.35 | mm | 0.0734 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5997 | mm | 0.00918 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
