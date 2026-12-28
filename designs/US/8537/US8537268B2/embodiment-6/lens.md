# Zoom lens, 8 elements, 5.273 to 12.369 mm, f/2.07 to 2.9

- lens: US8537268B2/embodiment-6
- source: US8537268B2
- example: Embodiment 6, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.273 to 12.369
- f_number: 2.07 to 2.9
- half_field_deg: 45.56 to 21.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 5.273 to 12.369 mm at f/2.07 to 2.9,
with a half field of 45.56 to 21.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2727 | 2.07103 | 45.5554 | 20.7225 | 4.5957 | 4.3931 | 3.9273 | 0.888766 |
| 2 | 8.0468 | 2.41838 | 31.5315 | 9.146 | 4.1208 | 6.0927 | 5.2222 | 0.883025 |
| 3 | 12.3694 | 2.90068 | 21.1435 | 1.5 | 3 | 8.1267 | 7.8234 | 0.866163 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180 | 2.255 | 1.68966 / 53 | element 1 |
| 2 | 7.307 | 4.745 | air | asphere |
| 3 | 14.169 | 2.2 | 1.92286 / 20.9 | element 2 |
| 4 | 19.406 | d4 | air |  |
| 5 | 10.553 | 1.962 | 1.8047 / 41 | element 3, asphere |
| 6 | -52 | 0.5 | 1.8061 / 33.3 | element 4 |
| 7 | 13.373 | d7 | air |  |
| 8 | infinity | 0.3 | air | stop |
| 9 | 10.541 | 2.65 | 1.68863 / 52.8 | element 5, asphere |
| 10 | -54.85 | 0.423 | air |  |
| 11 | 12.818 | 1.527 | 1.83481 / 42.7 | element 6 |
| 12 | -16.25 | 0.4 | 1.72825 / 28.3 | element 7 |
| 13 | 6.375 | d13 | air |  |
| 14 | 12.673 | 2.4 | 1.58332 / 59.1 | element 8 |
| 15 | 113.049 | d15 | air | asphere |
| 16 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.40127 | 5.54711E-04 | -4.64573E-06 | 4.83662E-08 | -2.33204E-10 | 0 |
| 5 | 2.31293 | -2.7354E-04 | -8.7099E-06 | 1.94308E-07 | -1.17334E-08 | 0 |
| 9 | -0.0827368 | -2.29106E-04 | 6.74133E-06 | -6.43867E-07 | 1.93663E-08 | 0 |
| 15 | 0 | 5.37389E-05 | 1.2063E-05 | -1.48221E-06 | 7.5942E-08 | -1.4695E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2727 | mm | 0.0211 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88877 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.5554 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 8.0468 | mm | 0.0322 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88303 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 12.3694 | mm | 0.0495 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.86616 | mm | 0.00618 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
