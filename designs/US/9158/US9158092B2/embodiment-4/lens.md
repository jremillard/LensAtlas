# Zoom lens, 15 elements, 17.51 to 82.451 mm, f/3.61 to 5.77

- lens: US9158092B2/embodiment-4
- source: US9158092B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.51 to 82.451
- f_number: 3.61 to 5.77
- half_field_deg: 34.95 to 7.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 15 elements and 5 aspheric
surfaces. The focal length is 17.51 to 82.451 mm at f/3.61 to 5.77, with a half field of 34.95 to
7.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d19 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.5101 | 3.60541 | 34.953 | 1 | 27.1147 | 1.6593 | 3.1 | 16.2874 | 14.949492 |
| 2 | 37.994 | 4.94459 | 15.4671 | 15.2321 | 11.8628 | 2.6791 | 7.3339 | 12.0534 | 14.949657 |
| 3 | 82.4515 | 5.76831 | 7.145 | 27.2073 | 1 | 1.5666 | 11.9603 | 7.4275 | 14.94874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.597 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 29.3488 | 8.0699 | 1.72916 / 54.7 | element 2 |
| 3 | -503.4893 | 0.1434 | 1.5134 / 52.9 | element 3 |
| 4 | -317.7339 | d4 | air | asphere |
| 5 | -285.0915 | 0.95 | 1.91082 / 35.2 | element 4 |
| 6 | 12.8458 | 3.827 | air |  |
| 7 | -34.4217 | 1.2 | 1.694 / 56.3 | element 5, asphere |
| 8 | 31.3584 | 0.15 | air |  |
| 9 | 22.1539 | 2.3761 | 1.94595 / 18 | element 6 |
| 10 | 195.3236 | d10 | air |  |
| 11 | 13.5211 | 3.0139 | 1.68893 / 31.2 | element 7 |
| 12 | 66.9966 | 0.15 | air |  |
| 13 | 23.771 | 0.6 | 1.90366 / 31.3 | element 8 |
| 14 | 9.4947 | 3.4658 | 1.5067 / 70.5 | element 9 |
| 15 | 302.2169 | d15 | air | asphere |
| 16 | infinity | 3.5 | air | stop |
| 17 | 31.7969 | 3.214 | 1.587 / 59.6 | element 10, asphere |
| 18 | -10.6734 | 0.5 | 1.84666 / 23.8 | element 11 |
| 19 | -19.1893 | d19 | air |  |
| 20 | 61.9157 | 0.6 | 1.91082 / 35.2 | element 12 |
| 21 | 13.2825 | 2.1897 | air |  |
| 22 | -10.522 | 0.5 | 1.7725 / 49.6 | element 13 |
| 23 | 388.1775 | 3.2046 | 1.7495 / 35 | element 14 |
| 24 | -12.1224 | d24 | air |  |
| 25 | 23.0437 | 5.0341 | 1.5067 / 70.5 | element 15 |
| 26 | -317.4017 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.71813E-06 | -7.27512E-10 | 0 | 0 |
| 7 | 0 | 7.08869E-06 | -1.79352E-07 | 2.99404E-09 | -2.30427E-11 |
| 15 | 0 | 8.05746E-05 | 2.31496E-07 | -7.31615E-10 | 3.44991E-11 |
| 17 | 0 | -8.15426E-06 | 2.3278E-07 | -1.20133E-08 | 2.22536E-10 |
| 26 | 0 | 7.79328E-06 | -5.20215E-08 | 3.54045E-11 | 3.28593E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5101 | mm | 0.07 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.95 | mm | 0.0598 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.953 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 37.994 | mm | 0.152 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.95 | mm | 0.0598 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 82.4515 | mm | 0.33 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.95 | mm | 0.0598 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
