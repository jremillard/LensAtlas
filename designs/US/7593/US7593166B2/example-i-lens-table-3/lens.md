# Zoom lens, 7 elements, 4.75 to 16.624 mm, f/2.9 to 5.94

- lens: US7593166B2/example-i-lens-table-3
- source: US7593166B2
- example: Example I-3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.624
- f_number: 2.9 to 5.94
- half_field_deg: 38.2 to 11.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.75 to 16.624 mm at f/2.9 to 5.94,
with a half field of 38.2 to 11.98 degrees. The table gives 3 positions.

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
| 1 | 4.75 | 2.89569 | 38.1962 | 13.1785 | 2.7747 | 4.2234 | 0.894467 |
| 2 | 8.7828 | 3.88959 | 22.4096 | 5.364 | 8.4785 | 3.8641 | 0.879736 |
| 3 | 16.6237 | 5.94234 | 11.9775 | 1.356 | 18.7823 | 2.4331 | 0.895189 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.53091 | 1 | 1.9 / 34.5 | element 1 |
| 2 | 4.88442 | 1.4359 | air | asphere |
| 3 | 8.12534 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 14.08892 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.66101 | 2.1 | 1.883 / 40.8 | element 3, asphere |
| 7 | -24.62172 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.94896 | 0.4769 | air |  |
| 9 | 17.06923 | 0.4 | 1.847 / 23.8 | element 5 |
| 10 | 15.11005 | 1.1441 | 1.62 / 60.3 | element 6 |
| 11 | -13.33749 | d11 | air |  |
| 12 | 17.5458 | 1.52 | 1.68863 / 52.8 | element 7, asphere |
| 13 | -32.20915 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.60017 | 2.31962E-03 | -6.70717E-05 | 2.62973E-06 | -8.18318E-08 | 1.83415E-09 | -1.36123E-11 |
| 3 | 0 | 1.087E-04 | -1.15403E-05 | 3.63218E-07 | -2.68257E-09 | -1.42622E-10 | 6.50563E-12 |
| 6 | -0.22179 | -2.86349E-04 | -5.5119E-06 | 2.0761E-06 | -3.28456E-07 | 0 | 0 |
| 12 | 0 | 7.26731E-05 | -1.1544E-05 | 3.00446E-07 | 0 | 0 | 0 |
| 13 | 0 | 4.25659E-04 | -4.10944E-05 | 2.53331E-06 | -1.01328E-07 | 1.92831E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Example I-3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89449 | mm | 0.006 | printed | lens table of Example I-3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.1962 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example I-3 in text.md |
| f_2 | focal length | position 2 | 8.7828 | mm | 0.0351 | printed | lens table of Example I-3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87977 | mm | 0.006 | printed | lens table of Example I-3 in text.md |
| f_3 | focal length | position 3 | 16.6237 | mm | 0.0665 | printed | lens table of Example I-3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.89527 | mm | 0.006 | printed | lens table of Example I-3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
