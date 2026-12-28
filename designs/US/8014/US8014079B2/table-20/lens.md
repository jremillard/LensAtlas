# Zoom lens, 9 elements, 4.615 to 43.076 mm, f/3.61 to 6.1

- lens: US8014079B2/table-20
- source: US8014079B2
- example: Table 20, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.615 to 43.076
- f_number: 3.61 to 6.1
- half_field_deg: 40.19 to 5.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 4 aspheric surfaces. The focal length is 4.615 to 43.076 mm at f/3.61 to 6.1,
with a half field of 40.19 to 5.01 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6153 | 3.60552 | 40.1883 | 0.3093 | 14.1863 | 7.0504 | 2.5432 | 0.91359 |
| 2 | 14.1102 | 5.07671 | 15.455 | 7.162 | 4.4186 | 10.3714 | 7.247 | 0.942973 |
| 3 | 43.0756 | 6.10243 | 5.0077 | 17.3053 | 1.1242 | 18.6596 | 4.7988 | 0.991406 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.1019 | 0.1 | 1.84666 / 23.8 | element 1 |
| 2 | 13.0929 | 3.6254 | 1.58332 / 59.1 | element 2 |
| 3 | -1065.7853 | d3 | air | asphere |
| 4 | 39.9758 | 0.1 | 1.8047 / 41 | element 3 |
| 5 | 4.6537 | 2.8034 | air |  |
| 6 | -12.2324 | 0.1 | 1.74993 / 45.4 | element 4 |
| 7 | 19.133 | 0.1311 | air |  |
| 8 | 12.1216 | 0.9274 | 1.99537 / 20.7 | element 5 |
| 9 | -138.8671 | d9 | air | asphere |
| 10 | infinity | 0.4 | air | stop |
| 11 | 4.4574 | 2.0564 | 1.51742 / 52.1 | element 6 |
| 12 | -18.9781 | 0.436 | air |  |
| 13 | 6.9066 | 0.9729 | 1.684 / 31.3 | element 7, asphere |
| 14 | 36.2692 | 0.1 | 1.99537 / 20.7 | element 8 |
| 15 | 5.3185 | d15 | air |  |
| 16 | 8.9958 | 1.4066 | 1.5161 / 63.4 | element 9, asphere |
| 17 | 32.2876 | d17 | air |  |
| 18 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 8.25308E-06 | -1.22493E-08 | 5.15824E-12 |
| 9 | 0 | -6.10967E-05 | 3.19013E-06 | 1.35922E-08 |
| 13 | 0 | -2.14168E-03 | -1.10355E-04 | -1.28631E-05 |
| 16 | 0 | -9.54847E-05 | 6.90485E-07 | 1.09447E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6153 | mm | 0.0185 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.91359 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.1883 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 14.1102 | mm | 0.0564 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.94299 | mm | 0.00706 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 43.0756 | mm | 0.172 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99154 | mm | 0.0215 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
