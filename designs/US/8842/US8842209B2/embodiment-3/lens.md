# Zoom lens, 17 elements, 12.419 to 115.761 mm, f/4.15 to 5.8

- lens: US8842209B2/embodiment-3
- source: US8842209B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.419 to 115.761
- f_number: 4.15 to 5.8
- half_field_deg: 40.7 to 5.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 17 elements and 5 aspheric surfaces. The focal length is 12.419
to 115.761 mm at f/4.15 to 5.8, with a half field of 40.7 to 5.23 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d23 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.4192 | 4.15023 | 40.6954 | 0.7 | 45.8266 | 5.9204 | 1.6 | 5 | 14.623738 |
| 2 | 37.9175 | 5.00038 | 15.7591 | 28.5768 | 17.9487 | 3.3289 | 3.6925 | 5.5001 | 14.699967 |
| 3 | 115.7607 | 5.8009 | 5.2283 | 45.5318 | 1 | 0.7 | 6.3152 | 5.5 | 14.661964 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.0364 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 56.0998 | 14.9879 | 1.497 / 81.6 | element 2 |
| 3 | 13731.5347 | 0.2 | air |  |
| 4 | 50.7772 | 7.4176 | 1.8042 / 46.5 | element 3 |
| 5 | 131.199 | d5 | air |  |
| 6 | 148.227 | 0.1 | 1.51358 / 51.6 | element 4, asphere |
| 7 | 83.3534 | 1 | 1.91082 / 35.2 | element 5 |
| 8 | 12.995 | 8.4426 | air |  |
| 9 | -26.5343 | 0.6 | 1.883 / 40.8 | element 6 |
| 10 | 82.1815 | 0.2 | air |  |
| 11 | 44.8596 | 3.0525 | 1.95906 / 17.5 | element 7 |
| 12 | -92.3071 | d12 | air |  |
| 13 | infinity | 1.8899 | air | stop |
| 14 | 228.5942 | 0.8182 | 1.92286 / 20.9 | element 8 |
| 15 | -3457.8162 | d15 | air |  |
| 16 | 14.8991 | 6.1415 | 1.51823 / 59 | element 9 |
| 17 | -40.329 | 0.2 | air |  |
| 18 | 42.6006 | 1.7078 | 1.58313 / 59.5 | element 10, asphere |
| 19 | -42.641 | 0.55 | 1.91082 / 35.2 | element 11 |
| 20 | 31.1449 | 1.3 | air |  |
| 21 | 20.2489 | 4.4287 | 1.58913 / 61.3 | element 12, asphere |
| 22 | -12.3842 | 0.5 | 1.84666 / 23.8 | element 13 |
| 23 | -18.001 | d23 | air |  |
| 24 | -52.0255 | 2.2392 | 1.92286 / 20.9 | element 14 |
| 25 | -11.7271 | 0.8 | 1.88202 / 37.2 | element 15 |
| 26 | 9.0137 | d26 | air | asphere |
| 27 | 19.73 | 19.1881 | 1.58332 / 59.1 | element 16, asphere |
| 28 | -10.742 | 0.7 | 2.001 / 29.1 | element 17 |
| 29 | -22.0496 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.53879E-05 | -4.94253E-08 | 6.31789E-11 | -3.17786E-14 |
| 18 | 0 | -5.85706E-05 | -5.1521E-07 | 1.15313E-10 | 2.1503E-12 |
| 21 | 0 | -7.03965E-05 | -1.21965E-08 | 2.44293E-09 | -3.68148E-11 |
| 26 | 0 | -9.95332E-05 | -1.55656E-06 | -1.76744E-08 | -1.24241E-11 |
| 27 | 0 | 5.80979E-05 | -1.31866E-07 | 4.93873E-10 | 4.16431E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4192 | mm | 0.0497 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.7 | mm | 0.0588 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.6954 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 37.9175 | mm | 0.152 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.7 | mm | 0.0588 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.7591 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 115.7607 | mm | 0.463 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.7 | mm | 0.0588 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.2283 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_1` (calculated 14.6237): printed BF 14.7 is the same at all positions; the
  table's paraxial focus is 14.62.
