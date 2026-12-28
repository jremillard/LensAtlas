# Zoom lens, 16 elements, 46.35 to 164.901 mm, f/4.12 to 5.77

- lens: US8611016B2/embodiment-5
- source: US8611016B2
- example: Embodiment 5, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.35 to 164.901
- f_number: 4.12 to 5.77
- half_field_deg: 13.45 to 3.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 16 elements and 3 aspheric surfaces. The focal length is 46.35
to 164.901 mm at f/4.12 to 5.77, with a half field of 13.45 to 3.75 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d8 | d10 | d19 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 46.3504 | 4.12011 | 13.4481 | 1 | 5.4738 | 28.6522 | 8.2124 | 9.4521 | 17.091996 |
| 2 | 82.4158 | 5.25328 | 7.3994 | 15.3477 | 5.1228 | 14.6555 | 9.5058 | 8.1587 | 17.091503 |
| 3 | 164.9008 | 5.76839 | 3.7506 | 30.7796 | 3.3464 | 1 | 3.2294 | 14.4352 | 17.089506 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.2156 | 1 | 1.80518 / 25.5 | element 1 |
| 2 | 41.849 | 4.8422 | 1.497 / 81.6 | element 2 |
| 3 | -451.3491 | 0.15 | air |  |
| 4 | 57.8536 | 3.2484 | 1.48749 / 70.4 | element 3 |
| 5 | -1298.8882 | d5 | air |  |
| 6 | 481.122 | 0.9 | 1.8061 / 33.3 | element 4 |
| 7 | 15.6056 | 2.186 | 1.94595 / 18 | element 5 |
| 8 | 29.5361 | d8 | air |  |
| 9 | -32.9128 | 0.7 | 1.62041 / 60.3 | element 6 |
| 10 | 255.1391 | d10 | air |  |
| 11 | 18.9846 | 4.022 | 1.7143 / 38.9 | element 7, asphere |
| 12 | -263.2516 | 1.5 | air | asphere |
| 13 | infinity | 1.5274 | air | stop |
| 14 | 107.1448 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 13.4281 | 3.8488 | 1.497 / 81.6 | element 9 |
| 16 | 292.3383 | 6.9607 | air |  |
| 17 | 23.3907 | 3.8437 | 1.5067 / 70.5 | element 10, asphere |
| 18 | -26.0011 | 0.8 | 1.80518 / 25.5 | element 11 |
| 19 | -34.2835 | d19 | air |  |
| 20 | 20.5716 | 0.6 | 1.83481 / 42.7 | element 12 |
| 21 | 13.0579 | 3.1108 | air |  |
| 22 | -28.4036 | 0.6 | 1.7725 / 49.6 | element 13 |
| 23 | 26.0589 | 2.9432 | 1.76182 / 26.6 | element 14 |
| 24 | -32.8083 | 0.15 | air |  |
| 25 | 50.2477 | 0.7685 | 1.7725 / 49.6 | element 15 |
| 26 | 18.1686 | d26 | air |  |
| 27 | 17.31 | 3.1831 | 1.5168 / 64.2 | element 16 |
| 28 | 28.2837 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | 0 | -9.65644E-06 | -8.2071E-09 |
| 12 | 0 | 3.90372E-06 | 1.18015E-08 |
| 17 | 0 | -2.08147E-05 | 2.47893E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.3504 | mm | 0.185 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.09 | mm | 0.0684 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.4481 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 82.4158 | mm | 0.33 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.09 | mm | 0.0684 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 164.9008 | mm | 0.66 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 17.09 | mm | 0.0825 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
