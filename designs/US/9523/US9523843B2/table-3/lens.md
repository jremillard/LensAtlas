# Zoom lens, 20 elements, 18.556 to 291.576 mm, f/3.63 to 5.88

- lens: US9523843B2/table-3
- source: US9523843B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.556 to 291.576
- f_number: 3.63 to 5.88
- half_field_deg: 38.94 to 2.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 20 elements and 3 aspheric surfaces. The focal length is 18.556 to
291.576 mm at f/3.63 to 5.88, with a half field of 38.94 to 2.71 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d23 | d28 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.55566 | 3.63338 | 38.94112 | 2.127 | 34.0778 | 3.362 | 9.4601 | 39.171624 |
| 2 | 103.95947 | 5.6273 | 7.46798 | 55.3228 | 11.3547 | 10.6767 | 2.1455 | 70.496506 |
| 3 | 291.57591 | 5.88308 | 2.71133 | 79.772 | 2 | 11.8221 | 1 | 82.476743 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.3806 | 2 | 1.883 / 40.77 | element 1 |
| 2 | 66.8356 | 9.2308 | 1.437 / 95 | element 2 |
| 3 | -341.1492 | 0.1 | air |  |
| 4 | 68.7895 | 6.9876 | 1.603 / 65.47 | element 3 |
| 5 | -2649.8932 | d5 | air |  |
| 6 | 84.7687 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 73.9375 | 1.2 | 1.83481 / 42.72 | element 5 |
| 8 | 16.9482 | 6.4297 | air |  |
| 9 | -53.1785 | 1 | 1.816 / 46.63 | element 6 |
| 10 | 46.7094 | 0.15 | air |  |
| 11 | 30.6392 | 5.3788 | 1.76182 / 26.56 | element 7 |
| 12 | -48.9688 | 1.3969 | air |  |
| 13 | -24.4225 | 1 | 1.816 / 46.63 | element 8 |
| 14 | 69.1045 | 2.5238 | 1.80809 / 22.79 | element 9 |
| 15 | -121.9436 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 66.0818 | 3.4359 | 1.59282 / 68.69 | element 10 |
| 18 | -50.3712 | 0.1 | air |  |
| 19 | 59.4265 | 2.7806 | 1.48749 / 70.45 | element 11 |
| 20 | -108.4787 | 0.1 | air |  |
| 21 | 49.6794 | 4.1166 | 1.48749 / 70.45 | element 12 |
| 22 | -33.8364 | 1 | 1.80809 / 22.79 | element 13 |
| 23 | -167.679 | d23 | air |  |
| 24 | -64.8924 | 1 | 1.6935 / 53.22 | element 14, asphere |
| 25 | 27.124 | 2.1444 | 1.76182 / 26.56 | element 15 |
| 26 | 65.8441 | 4.7317 | air |  |
| 27 | -25.1485 | 1 | 1.72916 / 54.66 | element 16 |
| 28 | -73.7286 | d28 | air |  |
| 29 | -448.3142 | 3.9005 | 1.58913 / 61.18 | element 17, asphere |
| 30 | -23.6418 | 0.1 | air |  |
| 31 | 37.4375 | 4.9809 | 1.48749 / 70.45 | element 18 |
| 32 | -44.9641 | 1.7325 | air |  |
| 33 | -102.6299 | 1 | 1.883 / 40.77 | element 19 |
| 34 | 23.1773 | 4.5117 | 1.54814 / 45.79 | element 20 |
| 35 | -619.0262 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.16398E-06 | -7.55222E-09 | -2.91689E-12 | 5.62106E-14 |
| 24 | 0 | 3.83569E-06 | -1.03578E-09 | 0 | 0 |
| 29 | 0 | -1.60868E-05 | 8.1636E-09 | -3.5502E-11 | 7.60058E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.55566 | mm | 0.0742 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.17162 | mm | 0.157 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.94112 deg, position 1 | 14.2 | mm | 0.284 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 103.95947 | mm | 0.416 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 70.49651 | mm | 0.282 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 291.57591 | mm | 1.17 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.47674 | mm | 0.33 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
