# Zoom lens, 19 elements, 14.5 to 120.628 mm, f/4.12 to 5.8

- lens: US8004585B2/embodiment-8
- source: US8004585B2
- example: Embodiment 8, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.5 to 120.628
- f_number: 4.12 to 5.8
- half_field_deg: 40.31 to 5.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 19 elements and 2 aspheric surfaces. The focal length is 14.5
to 120.628 mm at f/4.12 to 5.8, with a half field of 40.31 to 5.22 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d25 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.5 | 4.12045 | 40.3065 | 0.6 | 2.9 | 24.5466 | 2.786 | 14.949525 |
| 2 | 45.7985 | 4.9608 | 13.5211 | 22.5177 | 3.8 | 9.4198 | 2.8949 | 33.174643 |
| 3 | 120.6276 | 5.80028 | 5.2219 | 43.8164 | 7.1 | 2.17 | 4.4274 | 43.266752 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.0638 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 44.8246 | 4.944 | 1.497 / 81.6 | element 2 |
| 3 | 179.324 | 0.2 | air |  |
| 4 | 56.2168 | 3.9993 | 1.7725 / 49.6 | element 3 |
| 5 | 235.4477 | d5 | air |  |
| 6 | 40.8545 | 1 | 1.90366 / 31.3 | element 4 |
| 7 | 12.0417 | 5.6607 | air |  |
| 8 | -46.8775 | 0.7 | 1.8061 / 33.3 | element 5 |
| 9 | 49.7408 | 0.2 | air |  |
| 10 | 22.4768 | 3.6346 | 1.94595 / 18 | element 6 |
| 11 | -94.6274 | d11 | air |  |
| 12 | -23.499 | 0.7 | 1.8042 / 46.5 | element 7 |
| 13 | -836.2103 | d13 | air |  |
| 14 | infinity | 1.17 | air | stop |
| 15 | 17.3823 | 2.4335 | 1.694 / 56.3 | element 8 |
| 16 | -68.5539 | 0.3 | air | asphere |
| 17 | 12.8575 | 3.2796 | 1.618 / 63.4 | element 9 |
| 18 | -39.587 | 0.01 | 1.56732 / 42.8 | element 10 |
| 19 | -39.587 | 1.989 | 1.8061 / 33.3 | element 11 |
| 20 | 10.0663 | 0.9604 | air |  |
| 21 | 31.3876 | 2.2719 | 1.48749 / 70.4 | element 12 |
| 22 | -19.3889 | 1.0519 | air |  |
| 23 | -531.4726 | 1.915 | 1.84666 / 23.8 | element 13 |
| 24 | -12.1342 | 0.7 | 1.8061 / 33.3 | element 14 |
| 25 | 18.7577 | d25 | air |  |
| 26 | -86.827 | 1.7887 | 1.5176 / 63.5 | element 15 |
| 27 | -15.6855 | 1.8431 | air | asphere |
| 28 | -10.9809 | 0.7 | 1.8042 / 46.5 | element 16 |
| 29 | -22.084 | 0.2 | air |  |
| 30 | 26.9498 | 4.2247 | 1.51742 / 52.1 | element 17 |
| 31 | -12.3208 | 0.01 | 1.56732 / 42.8 | element 18 |
| 32 | -12.3208 | 0.7 | 1.8042 / 46.5 | element 19 |
| 33 | -27.2743 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | 4.31647E-05 | -1.18892E-07 | 1.91929E-09 | -1.91817E-11 | 0 |
| 27 | 0 | -4.60035E-05 | -2.87752E-07 | -6.89809E-09 | -8.47311E-11 | 6.07866E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.5 | mm | 0.058 | printed | TABLE-US-00030 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.95014 | mm | 0.0598 | printed | TABLE-US-00030 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.3065 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 45.7985 | mm | 0.183 | printed | TABLE-US-00030 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.17625 | mm | 0.133 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 120.6276 | mm | 0.483 | printed | TABLE-US-00030 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.27012 | mm | 0.173 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
