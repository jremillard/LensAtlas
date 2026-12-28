# Zoom lens, 14 elements, 4.45 to 49.086 mm, f/3.44 to 6.14

- lens: US8576492B2/embodiment-5
- source: US8576492B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 49.086
- f_number: 3.44 to 6.14
- half_field_deg: 43.92 to 4.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 14 elements and 6 aspheric surfaces. The focal length is 4.45 to 49.086 mm at f/3.44 to 6.14,
with a half field of 43.92 to 4.47 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 3.44052 | 43.9176 | 0.3 | 16.7821 | 2.671 | 3.3714 | 0.490748 |
| 2 | 15.0214 | 4.8331 | 14.3782 | 8.215 | 5.2667 | 8.4157 | 2.7502 | 0.501911 |
| 3 | 49.0864 | 6.13613 | 4.4694 | 17.49 | 0.884 | 11.0757 | 4.6374 | 0.458657 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.5056 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 20.3002 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 20.3002 | 2.2895 | 1.497 / 81.6 | element 3 |
| 4 | 162.761 | 0.15 | air |  |
| 5 | 20.7155 | 1.6235 | 1.618 / 63.4 | element 4 |
| 6 | 79.6074 | d6 | air |  |
| 7 | 90.1247 | 0.3 | 1.8047 / 41 | element 5, asphere |
| 8 | 5.011 | 3.457 | air | asphere |
| 9 | -8.0588 | 0.3 | 1.7725 / 49.6 | element 6 |
| 10 | -85.8826 | 0.3357 | air |  |
| 11 | 31.5291 | 1.0895 | 1.94595 / 18 | element 7 |
| 12 | -31.5291 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 5.7108 | 1.99 | 1.58332 / 59.1 | element 8, asphere |
| 15 | -17.526 | 0.7001 | air | asphere |
| 16 | 8.4261 | 1.2609 | 1.5168 / 64.2 | element 9 |
| 17 | -71.9027 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -71.9027 | 0.3 | 1.90366 / 31.3 | element 11 |
| 19 | 4.6885 | 0.3531 | air |  |
| 20 | 7.7965 | 1.2528 | 1.5431 / 56 | element 12 |
| 21 | -21.7003 | d21 | air |  |
| 22 | 48.8855 | 0.3 | 1.83481 / 42.7 | element 13 |
| 23 | 8.0819 | d23 | air |  |
| 24 | 8.0343 | 2.135 | 1.5431 / 56 | element 14, asphere |
| 25 | -166.6667 | 2.7367 | air | asphere |
| 26 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -3.18533E-04 | 3.55924E-05 | -1.01356E-06 | 9.22264E-09 | 0 | 0 | 0 |
| 8 | 0 | -5.37324E-04 | -2.34009E-05 | 1.04166E-05 | -9.38688E-07 | 4.07741E-08 | 1.5754E-11 | -3.87512E-11 |
| 14 | 0 | -6.22701E-04 | -5.86876E-06 | -4.35896E-06 | 5.04985E-07 | -3.59114E-08 | 0 | 0 |
| 15 | 0 | 2.35682E-04 | -9.86043E-06 | -1.51818E-06 | 8.50833E-08 | -1.43231E-08 | 0 | 0 |
| 24 | 0 | 6.44821E-05 | 2.92458E-06 | -2.26083E-06 | 8.03181E-08 | -1.32337E-09 | 0 | 0 |
| 25 | 0 | 4.83691E-04 | -3.72234E-05 | -1.14449E-06 | 3.63588E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.45 | mm | 0.0178 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49075 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.9176 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 15.0214 | mm | 0.0601 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.502 | mm | 0.00751 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.3782 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 49.0864 | mm | 0.196 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.45938 | mm | 0.0245 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.4694 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
