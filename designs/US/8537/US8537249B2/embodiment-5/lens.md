# Zoom lens, 13 elements, 14.42 to 67.899 mm, f/3.61 to 5.77

- lens: US8537249B2/embodiment-5
- source: US8537249B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.42 to 67.899
- f_number: 3.61 to 5.77
- half_field_deg: 39.82 to 8.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 13 elements and 4 aspheric surfaces. The focal length is 14.42
to 67.899 mm at f/3.61 to 5.77, with a half field of 39.82 to 8.87 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.4199 | 3.60542 | 39.8151 | 1 | 29.6858 | 3.1 | 6.4729 | 14.948841 |
| 2 | 31.2913 | 5.15047 | 19.2717 | 8.8472 | 14.1186 | 5.2584 | 12.0343 | 14.948332 |
| 3 | 67.8994 | 5.76893 | 8.8722 | 17.2942 | 2.1051 | 9.0148 | 11.8445 | 14.947105 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.0068 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 22.4545 | 8.3279 | 1.72916 / 54.7 | element 2 |
| 3 | 422.6024 | 0.1 | 1.5134 / 52.9 | element 3 |
| 4 | 574.5095 | d4 | air | asphere |
| 5 | 251.1281 | 1.15 | 1.91082 / 35.2 | element 4 |
| 6 | 11.8057 | 5.4454 | air |  |
| 7 | -32.2852 | 0.85 | 1.6968 / 55.5 | element 5 |
| 8 | 46.2317 | 0.15 | air |  |
| 9 | 24.3468 | 2.2815 | 1.94595 / 18 | element 6 |
| 10 | 105.6552 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 10.4712 | 2.3556 | 1.71736 / 29.5 | element 7 |
| 13 | 15.585 | 0.15 | air |  |
| 14 | 11.7432 | 0.5 | 1.90366 / 31.3 | element 8 |
| 15 | 6.8802 | 4.4538 | 1.5067 / 70.5 | element 9 |
| 16 | 105.0608 | 2.2021 | air | asphere |
| 17 | 33.319 | 2.9128 | 1.587 / 59.6 | element 10, asphere |
| 18 | -10.9359 | 0.5 | 1.8061 / 33.3 | element 11 |
| 19 | -18.9309 | d19 | air |  |
| 20 | 920.6327 | 0.6 | 1.8045 / 39.6 | element 12 |
| 21 | 11.7856 | d21 | air |  |
| 22 | 54.1873 | 4.0122 | 1.5067 / 70.5 | element 13 |
| 23 | -40.5581 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 1.57114E-06 | 0 |
| 16 | 0 | 1.51261E-04 | 0 |
| 17 | 0 | -2.17837E-05 | -9.6396E-08 |
| 23 | 0 | -2.17009E-05 | -1.16487E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4199 | mm | 0.0577 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.95 | mm | 0.0598 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8151 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 31.2913 | mm | 0.125 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.95 | mm | 0.0598 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 67.8994 | mm | 0.272 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.95 | mm | 0.0598 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
