# Zoom lens, 6 elements, 4.457 to 15.599 mm, f/2.89 to 5.77

- lens: US7742235B2/table-13
- source: US7742235B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.457 to 15.599
- f_number: 2.89 to 5.77
- half_field_deg: 39.97 to 12.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 4.457 to 15.599 mm at f/2.89 to 5.77,
with a half field of 39.97 to 12.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.4571 | 2.88754 | 39.966 | 12.9157 | 2.7747 | 4.3294 |
| 2 | 8.7833 | 3.98155 | 22.4502 | 4.8287 | 8.8214 | 3.951 |
| 3 | 15.5991 | 5.77047 | 12.7826 | 1.356 | 17.8788 | 2.9048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.24418 | 1 | 2.0114 / 39.5 | element 1 |
| 2 | 4.86597 | 1.7791 | air | asphere |
| 3 | 8.40003 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 13.11235 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.76772 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 7 | -12.3233 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 4.28005 | 0.4769 | air |  |
| 9 | 15.25254 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 10 | -15.25254 | d10 | air |  |
| 11 | 34.991 | 1.52 | 1.66547 / 55.2 | element 6, asphere |
| 12 | -18.93338 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | 0 | air |  |
| 15 | infinity | 0.89301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.19386 | 8.96521E-04 | 4.59764E-06 | -8.07084E-07 | 3.88915E-08 | -8.10532E-10 | 1.45996E-11 |
| 3 | 0 | 1.02754E-04 | 6.90901E-07 | -9.90679E-07 | 6.89435E-08 | -2.14111E-09 | 2.99375E-11 |
| 6 | -0.211148 | -3.27702E-04 | 2.43383E-05 | -9.53606E-06 | 1.06365E-06 | 0 | 0 |
| 11 | 0 | -8.31179E-04 | 1.37132E-05 | -1.86462E-06 | 0 | 0 | 0 |
| 12 | 0 | -5.84551E-04 | 3.54458E-06 | -1.11944E-06 | -1.83083E-08 | 5.93006E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4571 | mm | 0.0178 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89301 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.966 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 8.7833 | mm | 0.0351 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.89029 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.4502 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 15.5991 | mm | 0.0624 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.89903 | mm | 0.0078 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.7826 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
