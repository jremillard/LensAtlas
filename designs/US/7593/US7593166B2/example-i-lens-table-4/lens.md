# Zoom lens, 7 elements, 4.75 to 16.623 mm, f/2.89 to 5.88

- lens: US7593166B2/example-i-lens-table-4
- source: US7593166B2
- example: Example I-4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.623
- f_number: 2.89 to 5.88
- half_field_deg: 38.2 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.75 to 16.623 mm at f/2.89 to 5.88,
with a half field of 38.2 to 12 degrees. The table gives 3 positions.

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
| 1 | 4.75 | 2.88768 | 38.2029 | 13.7768 | 2.7747 | 4.2182 | 0.891844 |
| 2 | 8.7828 | 3.88881 | 22.3849 | 5.7107 | 8.5814 | 3.7151 | 0.869692 |
| 3 | 16.6233 | 5.88165 | 12.0027 | 1.356 | 18.4868 | 2.4331 | 0.88796 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.42437 | 1 | 1.90366 / 31.3 | element 1 |
| 2 | 4.89776 | 1.1847 | air | asphere |
| 3 | 8.0891 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 16.88754 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.65929 | 2.1 | 1.883 / 40.8 | element 3, asphere |
| 7 | -24.62172 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.94896 | 0.4769 | air |  |
| 9 | 19.29167 | 0.4 | 1.847 / 23.8 | element 5 |
| 10 | 14.65353 | 1.1441 | 1.66651 / 57.1 | element 6 |
| 11 | -14.06101 | d11 | air |  |
| 12 | 18.75724 | 1.52 | 1.68863 / 52.8 | element 7, asphere |
| 13 | -27.55419 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.65953 | 2.30407E-03 | -7.27546E-05 | 2.5741E-06 | -7.70188E-08 | 1.82432E-09 | -1.19096E-11 |
| 3 | 0 | 1.087E-04 | -1.27248E-05 | 3.93223E-07 | -6.10505E-09 | -7.18248E-11 | 9.95377E-12 |
| 6 | -0.225155 | -2.98075E-04 | 5.33405E-06 | -1.23773E-06 | 2.34913E-08 | 0 | 0 |
| 12 | 0 | 1.79016E-04 | -1.52889E-05 | 6.51122E-07 | 0 | 0 | 0 |
| 13 | 0 | 5.32531E-04 | -4.17758E-05 | 2.66353E-06 | -9.39823E-08 | 1.8634E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Example I-4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89182 | mm | 0.006 | printed | lens table of Example I-4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.2028 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example I-4 in text.md |
| f_2 | focal length | position 2 | 8.7828 | mm | 0.0351 | printed | lens table of Example I-4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.86963 | mm | 0.006 | printed | lens table of Example I-4 in text.md |
| f_3 | focal length | position 3 | 16.6233 | mm | 0.0665 | printed | lens table of Example I-4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88776 | mm | 0.006 | printed | lens table of Example I-4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
