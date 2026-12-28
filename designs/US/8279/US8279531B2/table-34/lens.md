# Zoom lens, 9 elements, 5.06 to 22.062 mm, f/3.42 to 6.1

- lens: US8279531B2/table-34
- source: US8279531B2
- example: Table 34, TABLE-US-00034 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 22.062
- f_number: 3.42 to 6.1
- half_field_deg: 40.95 to 9.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 7 aspheric surfaces. The focal length is 5.06 to 22.062 mm at f/3.42 to 6.1,
with a half field of 40.95 to 9.67 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.41995 | 40.9469 | 17.0121 | 3.6 | 2.6796 | 0.382601 |
| 2 | 10.9694 | 5.39056 | 19.4263 | 8.217 | 4.9358 | 10.1389 | 0.34533 |
| 3 | 22.0616 | 6.10017 | 9.6732 | 0.9 | 12.0735 | 10.3182 | 0.365052 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.169 | 0.5 | 1.85976 / 40.6 | element 1, asphere |
| 2 | 8.6754 | 2.4 | air | asphere |
| 3 | infinity | 8.2 | 1.90366 / 31.3 |  |
| 4 | infinity | 1.9465 | air |  |
| 5 | -8.3676 | 0.4 | 1.72916 / 54.7 | element 2 |
| 6 | 80.2664 | 1.3162 | 1.84666 / 23.8 | element 3 |
| 7 | -17.3331 | d7 | air |  |
| 8 | infinity | -0.2 | air | stop |
| 9 | 7.3514 | 3.6217 | 1.51443 / 63.3 | element 4, asphere |
| 10 | -23.0686 | 0.3 | air |  |
| 11 | 13.5518 | 1.9876 | 1.497 / 81.6 | element 5 |
| 12 | -13.3455 | 0.4 | 1.8061 / 33.3 | element 6 |
| 13 | 11.422 | 0.8679 | air |  |
| 14 | 12.6419 | 1.8153 | 1.51443 / 63.3 | element 7, asphere |
| 15 | -16.0029 | d15 | air |  |
| 16 | -30.4499 | 1 | 1.60602 / 57.4 | element 8, asphere |
| 17 | 8.1558 | d17 | air |  |
| 18 | 20.7954 | 2.753 | 1.60602 / 57.4 | element 9, asphere |
| 19 | -16.9168 | 3 | air | asphere |
| 20 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.80957E-05 | 5.75334E-06 | -4.57318E-08 | 0 |
| 2 | 0 | -1.53579E-04 | 3.15322E-06 | 1.87487E-07 | -2.34224E-09 |
| 9 | 0.272796 | -2.60368E-04 | -6.79034E-06 | 8.12022E-08 | -4.68069E-09 |
| 14 | 0 | -6.83488E-04 | -2.1864E-06 | -2.68525E-07 | 0 |
| 16 | 0 | -1.22448E-05 | -4.57264E-06 | -6.2766E-09 | 0 |
| 18 | 0 | 1.96392E-04 | -4.52179E-06 | -2.5022E-07 | 0 |
| 19 | 0 | 5.97787E-04 | -2.33004E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00034 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.38267 | mm | 0.006 | printed | TABLE-US-00034 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.9469 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00034 or the text next to it |
| f_2 | focal length | position 2 | 10.9694 | mm | 0.0439 | printed | TABLE-US-00034 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.34548 | mm | 0.006 | printed | TABLE-US-00034 or the text next to it |
| f_3 | focal length | position 3 | 22.0616 | mm | 0.0882 | printed | TABLE-US-00034 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.36524 | mm | 0.011 | printed | TABLE-US-00034 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
