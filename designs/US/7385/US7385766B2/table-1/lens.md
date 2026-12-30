# Zoom lens, 12 elements, 1 to 14.1 mm, f/2.86 to 4.03

- lens: US7385766B2/table-1
- source: US7385766B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 14.1
- f_number: 2.86 to 4.03
- half_field_deg: 36.69 to 3.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system and image
capturing apparatus". It has 12 elements and 2 aspheric surfaces. The focal length is 1 to 14.1 mm
at f/2.86 to 4.03, with a half field of 36.69 to 3.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d17 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.86 | 36.685 | 0.169 | 7.929 | 1.44 | 1.635 | 0.15166 |
| 2 | 3.014 | 3.77 | 14.445 | 3.172 | 3.619 | 0.901 | 2.765 | 0.166699 |
| 3 | 14.1 | 4.03 | 3.11 | 6.61 | 0.488 | 1.789 | 2.051 | 0.492211 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3535 | 0.272 | 1.90366 / 31.1 | element 1 |
| 2 | 6.6271 | 0.956 | 1.497 / 81.6 | element 2 |
| 3 | -68.6237 | 0.038 | air |  |
| 4 | 6.2777 | 0.798 | 1.603 / 65.5 | element 3 |
| 5 | 33.5232 | d5 | air |  |
| 6 | 33.5232 | 0.113 | 1.883 / 40.8 | element 4 |
| 7 | 1.9369 | 0.744 | air |  |
| 8 | -5.588 | 0.131 | 1.755 / 52.3 | element 5 |
| 9 | 5.9909 | 0.188 | air |  |
| 10 | 4.3925 | 0.349 | 1.94596 / 18 | element 6 |
| 11 | 27.3383 | d11 | air |  |
| 12 | infinity | 0.225 | air | stop |
| 13 | 4.5071 | 0.197 | 1.58313 / 59.5 | element 7, asphere |
| 14 | 79.4707 | d14 | air |  |
| 15 | 25.1784 | 0.28 | 1.6968 / 55.3 | element 8 |
| 16 | -1.9802 | 0.075 | 1.7552 / 27.5 | element 9 |
| 17 | -4.1042 | d17 | air |  |
| 18 | 23.4952 | 0.094 | 1.883 / 40.8 | element 10 |
| 19 | 2.8167 | 0.282 | air |  |
| 20 | 3.0357 | 0.563 | 1.8208 / 42.7 | element 11, asphere |
| 21 | -2.1723 | 0.094 | 1.76182 / 26.6 | element 12 |
| 22 | -16.5286 | 1.668 | air |  |
| 23 | infinity | 0.391 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -8.22452E-03 | 4.06029E-04 | 7.55149E-04 | -1.70743E-03 |
| 20 | 0 | -4.14312E-03 | -4.1183E-03 | 3.43414E-03 | -1.00723E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.15 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 3.014 | mm | 0.0121 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.15 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 14.1 | mm | 0.0564 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.15 | mm | 0.006 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 0.9944), `f_2`
  (calculated 2.9552), `bf_2` (calculated 0.1667), `f_3` (calculated 13.102), `bf_3` (calculated
  0.4922).
- Half field at position 2: the patent prints 8.89 degrees for the whole angle, a lost digit. The
  image heights of the other positions show that 28.89 is meant.
- Positions 2 and 3 do not meet the printed focal length and focus. One number of the first group is
  probably misprinted: the patent prints the radius 33.5232 for both surface 5 and surface 6, and
  with about 38.2 for surface 5 all positions come out right. Other numbers of the group could be
  wrong instead (radius of surface 3 or 4), so the table is kept as printed.
