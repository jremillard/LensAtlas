# Zoom lens, 12 elements, 4.753 to 83.979 mm, f/2.92 to 5.04

- lens: US8212913B2/table-7
- source: US8212913B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.753 to 83.979
- f_number: 2.92 to 5.04
- half_field_deg: 38.57 to 2.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 4 aspheric surfaces. The focal length is 4.753 to 83.979 mm at f/2.92 to
5.04, with a half field of 38.57 to 2.43 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7527 | 2.91865 | 38.5658 | 0.6 | 29.4831 | 6.5761 | 4.8935 |
| 2 | 33.0026 | 3.30336 | 6.294 | 24.4631 | 3.3553 | 3.4161 | 11.287 |
| 3 | 83.9794 | 5.03762 | 2.4278 | 29.3748 | 2.1 | 23.0855 | 2.0923 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.62133 | 1.15 | 1.84666 / 23.8 | element 1 |
| 2 | 30.94094 | 4.7458 | 1.497 / 81.6 | element 2 |
| 3 | 2563.71125 | 0.15 | air |  |
| 4 | 27.26452 | 3.084 | 1.74676 / 49.5 | element 3 |
| 5 | 59.74032 | d5 | air |  |
| 6 | 31.36034 | 0.7 | 2.0006 / 25.5 | element 4 |
| 7 | 7.63968 | 4.3993 | air |  |
| 8 | -19.60369 | 0.8 | 1.725 / 54 | element 5, asphere |
| 9 | 21.36682 | 1.154 | air | asphere |
| 10 | 17.76074 | 2.3189 | 1.92286 / 20.9 | element 6 |
| 11 | -29.7135 | 0.45 | 1.8053 / 41.1 | element 7 |
| 12 | 131.71172 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 8.93187 | 1.7941 | 1.68441 / 56 | element 8 |
| 15 | 215.91767 | 2.5429 | air |  |
| 16 | 10.91837 | 2.0416 | 1.66942 / 46.6 | element 9, asphere |
| 17 | -8.73541 | 0.5235 | 1.72812 / 29.5 | element 10 |
| 18 | 7.07039 | d18 | air |  |
| 19 | 13.4297 | 3.1933 | 1.57066 / 61.6 | element 11, asphere |
| 20 | -15.40937 | 0.45 | 1.847 / 23.8 | element 12 |
| 21 | -32.10015 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.47919E-04 | -1.10265E-05 | 1.53573E-07 | -1.01357E-09 |
| 9 | 0 | 3.35472E-04 | -1.13508E-05 | 1.6425E-07 | -9.04682E-10 |
| 16 | 0 | -3.01134E-04 | -1.93372E-06 | -3.62595E-07 | 8.10901E-09 |
| 19 | 0 | -2.32545E-05 | 1.43861E-06 | -1.82598E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7527 | mm | 0.019 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5658 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 33.0026 | mm | 0.132 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.294 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 83.9794 | mm | 0.336 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4278 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
