# Zoom lens, 7 elements, 4.75 to 16.623 mm, f/2.89 to 5.89

- lens: US7593166B2/example-i-lens-table-2
- source: US7593166B2
- example: Example I-2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.623
- f_number: 2.89 to 5.89
- half_field_deg: 38.2 to 12.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.75 to 16.623 mm at f/2.89 to 5.89,
with a half field of 38.2 to 12.07 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.75 | 2.89454 | 38.2011 | 14.1997 | 2.7689 | 4.7002 | 0.899802 |
| 2 | 8.7824 | 3.90874 | 22.4995 | 5.9266 | 8.8727 | 3.9733 | 0.875128 |
| 3 | 16.6235 | 5.89289 | 12.0701 | 1.356 | 18.9116 | 2.4331 | 0.897705 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.66439 | 1 | 1.9 / 34.5 | element 1 |
| 2 | 5.40084 | 1.8811 | air | asphere |
| 3 | 10.4455 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 19.1389 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.30187 | 2.1 | 1.80359 / 40.8 | element 3, asphere |
| 7 | 9.00636 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.8022 | 0.4769 | air |  |
| 9 | 16.87118 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 10 | -5.82973 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | -14.99537 | d11 | air |  |
| 12 | 34.991 | 1.52 | 1.66547 / 55.2 | element 7, asphere |
| 13 | -18.48471 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.12925 | 5.48369E-04 | 7.72611E-06 | -2.64321E-07 | -3.19936E-08 | 2.34491E-09 | -3.96504E-11 |
| 3 | 0 | 1.068E-04 | 4.43655E-06 | -4.86355E-07 | 8.76126E-09 | 4.36507E-10 | -1.15222E-11 |
| 6 | -0.197189 | -2.66278E-04 | -1.92462E-05 | 3.71578E-06 | -3.91119E-07 | 0 | 0 |
| 12 | 0 | -1.62384E-04 | -1.51084E-05 | -1.23048E-06 | 0 | 0 | 0 |
| 13 | 0 | 1.15749E-04 | -2.32409E-05 | -1.12886E-06 | 8.83729E-09 | 1.6335E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Example I-2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89984 | mm | 0.006 | printed | lens table of Example I-2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.201 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example I-2 in text.md |
| f_2 | focal length | position 2 | 8.7824 | mm | 0.0351 | printed | lens table of Example I-2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.8752 | mm | 0.006 | printed | lens table of Example I-2 in text.md |
| f_3 | focal length | position 3 | 16.6235 | mm | 0.0665 | printed | lens table of Example I-2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.89786 | mm | 0.006 | printed | lens table of Example I-2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
