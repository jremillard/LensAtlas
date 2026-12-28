# Zoom lens, 9 elements, 4.614 to 34.576 mm, f/3.6 to 6.1

- lens: US8014079B2/table-2
- source: US8014079B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.614 to 34.576
- f_number: 3.6 to 6.1
- half_field_deg: 40.24 to 6.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 6 aspheric surfaces. The focal length is 4.614 to 34.576 mm at f/3.6 to 6.1,
with a half field of 40.24 to 6.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6144 | 3.60485 | 40.242 | 0.3 | 9.4785 | 3.15 | 3.8949 | 4.5557 | 0.901691 |
| 2 | 12.6373 | 5.00754 | 16.8085 | 7.1976 | 1.8338 | 3.15 | 8.7628 | 6.0178 | 0.922871 |
| 3 | 34.5762 | 6.10263 | 6.2694 | 14.9737 | 0.3 | 1.47 | 17.2798 | 2.7659 | 0.967033 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.528 | 0.5 | 1.84666 / 23.8 | element 1 |
| 2 | 11.7392 | 2.6087 | 1.58332 / 59.1 | element 2 |
| 3 | 1209.6033 | d3 | air | asphere |
| 4 | 213.9719 | 0.3 | 1.8047 / 41 | element 3 |
| 5 | 4.3134 | 2.3683 | air | asphere |
| 6 | -12.0292 | 0.3 | 1.74993 / 45.4 | element 4 |
| 7 | 56.7803 | 0.2242 | air |  |
| 8 | 13.6382 | 0.9993 | 1.99537 / 20.7 | element 5 |
| 9 | -84.0416 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 5.1832 | 3.4237 | 1.51835 / 70.3 | element 6, asphere |
| 12 | -14.4673 | 0.1114 | air | asphere |
| 13 | 6.4142 | 0.9474 | 1.60602 / 57.4 | element 7 |
| 14 | 13.28 | 0.3 | 1.84666 / 23.8 | element 8 |
| 15 | 4.7113 | d15 | air |  |
| 16 | 21.1427 | 1.3465 | 1.51835 / 70.3 | element 9, asphere |
| 17 | -27.4022 | d17 | air | asphere |
| 18 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.73935E-06 | 2.01529E-07 | -6.57286E-09 | 4.68826E-11 | 1.10311E-12 | -1.55602E-14 |
| 5 | 0 | -5.00762E-04 | -6.90163E-05 | 2.16078E-05 | -3.70181E-06 | 2.74194E-07 | -7.99916E-09 |
| 11 | 0 | -2.89479E-04 | 4.08999E-05 | 1.11002E-06 | -6.50928E-08 | -3.06626E-10 | -7.38863E-16 |
| 12 | 0 | 1.51249E-03 | 1.03975E-04 | -2.90138E-06 | 7.94844E-07 | -1.32978E-08 | -1.27569E-15 |
| 16 | 0 | -6.52563E-04 | 9.96884E-05 | -7.95833E-06 | 1.69209E-07 | 0 | 0 |
| 17 | 0 | -6.32636E-04 | 9.7608E-05 | -8.09954E-06 | 1.75608E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6144 | mm | 0.0185 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.90174 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.242 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.6373 | mm | 0.0505 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.92299 | mm | 0.00632 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 34.5762 | mm | 0.138 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.96731 | mm | 0.0173 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
