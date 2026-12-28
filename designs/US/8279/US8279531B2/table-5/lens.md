# Zoom lens, 9 elements, 6.172 to 27.773 mm, f/3.42 to 6.1

- lens: US8279531B2/table-5
- source: US8279531B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.172 to 27.773
- f_number: 3.42 to 6.1
- half_field_deg: 35.35 to 7.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 6 aspheric surfaces. The focal length is 6.172 to 27.773 mm at f/3.42 to 6.1,
with a half field of 35.35 to 7.8 degrees. The table gives 3 positions.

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
| 1 | 6.1719 | 3.41944 | 35.3519 | 16.3236 | 3.8 | 4.154 | 0.379927 |
| 2 | 10.9699 | 4.76199 | 19.9384 | 9.9741 | 5.0398 | 9.2637 | 0.386339 |
| 3 | 27.7733 | 6.09949 | 7.8018 | 0.9 | 14.8262 | 8.5514 | 0.339948 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.2987 | 0.7 | 1.8047 / 41 | element 1 |
| 2 | 9.1212 | 2.3036 | air | asphere |
| 3 | infinity | 8.76 | 1.84666 / 23.8 |  |
| 4 | infinity | 1.5558 | air |  |
| 5 | -9.8826 | 0.4 | 1.72916 / 54.7 | element 2 |
| 6 | 18.4415 | 1.3294 | 1.84666 / 23.8 | element 3 |
| 7 | -61.6631 | d7 | air |  |
| 8 | infinity | -0.2 | air | stop |
| 9 | 8.056 | 2.3945 | 1.51443 / 63.3 | element 4, asphere |
| 10 | -55.4667 | 0.3 | air |  |
| 11 | 9.5276 | 2.5556 | 1.497 / 81.6 | element 5 |
| 12 | -15.0627 | 0.4 | 1.8061 / 33.3 | element 6 |
| 13 | 14.7746 | 0.5489 | air |  |
| 14 | 18.217 | 1.7942 | 1.51443 / 63.3 | element 7, asphere |
| 15 | -13.2736 | d15 | air |  |
| 16 | -24.9925 | 0.7 | 1.60602 / 57.4 | element 8, asphere |
| 17 | 6.0244 | d17 | air |  |
| 18 | 12.1642 | 2.7804 | 1.60602 / 57.4 | element 9, asphere |
| 19 | -23.3869 | 3 | air | asphere |
| 20 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.14435E-05 | -1.42629E-06 | 8.46111E-08 | -1.65884E-09 |
| 9 | -0.537131 | 1.10009E-04 | -7.66573E-07 | 1.26355E-07 | -4.748E-10 |
| 14 | 0 | -9.53499E-04 | -2.03088E-06 | -5.12543E-07 | 0 |
| 16 | 0 | 2.2412E-04 | -2.16424E-05 | 2.46375E-06 | 0 |
| 18 | 0 | 3.24834E-04 | 5.65419E-06 | -4.96504E-08 | 0 |
| 19 | 0 | 5.49934E-04 | -3.71238E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1719 | mm | 0.0247 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.38005 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.3519 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.9699 | mm | 0.0439 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.38658 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 27.7733 | mm | 0.111 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.34042 | mm | 0.0139 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
