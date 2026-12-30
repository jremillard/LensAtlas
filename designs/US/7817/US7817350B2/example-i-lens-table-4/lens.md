# Zoom lens, 6 elements, 4.76 to 15.91 mm, f/3.33 to 5.86

- lens: US7817350B2/example-i-lens-table-4
- source: US7817350B2
- example: Example I lens table 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 15.91
- f_number: 3.33 to 5.86
- half_field_deg: 32.35 to 12.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 6 aspheric surfaces. The focal length is 4.76 to 15.91 mm at f/3.33 to 5.86,
with a half field of 32.35 to 12.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.76 | 3.33 | 32.35 | 15.72 | 2.78 | 5.819545 |
| 2 | 8.7 | 4.22 | 21.04 | 6.65 | 8.44 | 5.331332 |
| 3 | 15.91 | 5.86 | 12.25 | 1.93 | 17.87 | 3.9994 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 1.1 | 1.8047 / 41 | element 1 |
| 2 | 5.281 | 1.674 | air | asphere |
| 3 | 9.265 | 1.965 | 1.9972 / 20.6 | element 2, asphere |
| 4 | 22.687 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.438 | 2.276 | 1.8047 / 41 | element 3, asphere |
| 7 | -7.816 | 0.4 | 1.7552 / 27.5 | element 4 |
| 8 | 3.866 | 0.721 | air |  |
| 9 | 13.611 | 1.007 | 1.52996 / 55.8 | element 5, asphere |
| 10 | -19.473 | d10 | air |  |
| 11 | 18.777 | 1.637 | 1.66547 / 55.2 | element 6, asphere |
| 12 | -29.474 | d12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.713953 | -3.66962E-04 | 6.98415E-06 | -8.06128E-07 | 3.17119E-08 | -4.09395E-10 |
| 3 | -0.559363 | -5.61116E-05 | 2.42043E-06 | -4.40355E-07 | 1.98271E-08 | -2.68197E-10 |
| 6 | -0.558819 | 1.84074E-04 | 4.56058E-05 | -3.48862E-06 | -5.73009E-07 | 1.31573E-07 |
| 9 | 0 | -5.66137E-04 | 2.59802E-05 | -1.11568E-04 | 4.27182E-05 | -5.68923E-06 |
| 11 | 0 | 3.24793E-04 | -1.82952E-05 | -1.74384E-06 | 1.19184E-07 | -2.44258E-09 |
| 12 | 0 | 8.14331E-04 | -6.08137E-05 | 9.65844E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | lens table of Example I lens table 4 in text.md |
| f_2 | focal length | position 2 | 8.7 | mm | 0.051 | printed | lens table of Example I lens table 4 in text.md |
| f_3 | focal length | position 3 | 15.91 | mm | 0.0636 | printed | lens table of Example I lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent mentions two plane plates in front of the image and gives no dimensions, so the last
  thickness here is longer than the printed d12 (4.34, 3.87, 2.55).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
