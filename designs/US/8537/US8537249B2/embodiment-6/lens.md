# Zoom lens, 13 elements, 15.45 to 72.749 mm, f/3.61 to 5.77

- lens: US8537249B2/embodiment-6
- source: US8537249B2
- example: Embodiment 6, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 72.749
- f_number: 3.61 to 5.77
- half_field_deg: 38.07 to 8.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 13 elements and 4 aspheric surfaces. The focal length is 15.45
to 72.749 mm at f/3.61 to 5.77, with a half field of 38.07 to 8.29 degrees. The table gives 3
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
| 1 | 15.4499 | 3.60501 | 38.0736 | 1 | 29.2037 | 3.1 | 8.0163 | 14.94876 |
| 2 | 33.526 | 5.15015 | 18.0293 | 8.8945 | 13.8181 | 5.2151 | 13.3922 | 14.948074 |
| 3 | 72.7493 | 5.76899 | 8.2906 | 17.7046 | 2.0865 | 8.2694 | 13.2594 | 14.947295 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.071 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 21.6931 | 7.4515 | 1.72916 / 54.7 | element 2 |
| 3 | 545.3504 | 0.1 | 1.5134 / 52.9 | element 3 |
| 4 | 793.0188 | d4 | air | asphere |
| 5 | 385.581 | 1.15 | 1.91082 / 35.2 | element 4 |
| 6 | 11.9935 | 5.0958 | air |  |
| 7 | -31.5926 | 0.85 | 1.6968 / 55.5 | element 5 |
| 8 | 47.7456 | 0.15 | air |  |
| 9 | 24.8399 | 2.2628 | 1.94595 / 18 | element 6 |
| 10 | 127.0774 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 10.7886 | 2.3134 | 1.71736 / 29.5 | element 7 |
| 13 | 16.0246 | 0.15 | air |  |
| 14 | 12.2022 | 0.5 | 1.90366 / 31.3 | element 8 |
| 15 | 7.1808 | 4.6154 | 1.5067 / 70.5 | element 9 |
| 16 | 161.5343 | 2.1853 | air | asphere |
| 17 | 33.9667 | 3.053 | 1.587 / 59.6 | element 10, asphere |
| 18 | -11.4187 | 0.5 | 1.8061 / 33.3 | element 11 |
| 19 | -19.5153 | d19 | air |  |
| 20 | 443.4521 | 0.6 | 1.8045 / 39.6 | element 12 |
| 21 | 11.8451 | d21 | air |  |
| 22 | 57.3372 | 3.9527 | 1.5067 / 70.5 | element 13 |
| 23 | -43.3036 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 1.70243E-06 | 0 |
| 16 | 0 | 1.42185E-04 | 0 |
| 17 | 0 | -1.9798E-05 | -1.62905E-07 |
| 23 | 0 | -1.96388E-05 | -9.98887E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.4499 | mm | 0.0618 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.95 | mm | 0.0598 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.0736 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 33.526 | mm | 0.134 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.95 | mm | 0.0598 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 72.7493 | mm | 0.291 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.95 | mm | 0.0598 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
