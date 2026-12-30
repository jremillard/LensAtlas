# Zoom lens, 14 elements, 10.46 to 109.66 mm, f/2.98 to 5.84

- lens: US8619373B2/example-13
- source: US8619373B2
- example: Example 13, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.46 to 109.66
- f_number: 2.98 to 5.84
- half_field_deg: 40.57 to 4.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith,
and method for manufacturing zoom lens". It has 14 elements and 3 aspheric surfaces. The focal
length is 10.46 to 109.66 mm at f/2.98 to 5.84, with a half field of 40.57 to 4.37 degrees. The
table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.46 | 2.98 | 40.57 | 1.2 | 17.9482 | 4 | 16.6828 | 0.492601 |
| 2 | 15.92 | 3.51 | 28.175 | 3.9752 | 11.7968 | 3.2562 | 23.4049 | 0.49445 |
| 3 | 37.76 | 4.8 | 12.435 | 16.4679 | 5.6218 | 2.3282 | 38.8279 | 0.491395 |
| 4 | 109.66 | 5.84 | 4.37 | 33.9975 | 1.1 | 1.554 | 50.6064 | 0.495123 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.3286 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 41.2046 | 3.97 | 1.497 / 81.54 | element 2 |
| 3 | -1382.8047 | 0.5 | air |  |
| 4 | 40.7219 | 2.84 | 1.603 / 65.44 | element 3 |
| 5 | 101.6759 | d5 | air |  |
| 6 | 371.2084 | 1 | 1.80139 / 45.45 | element 4 |
| 7 | 9.7057 | 3.86 | air | asphere |
| 8 | -72.6688 | 0.85 | 1.816 / 46.62 | element 5 |
| 9 | 24.8973 | 0.1 | air |  |
| 10 | 18.5207 | 3.55 | 1.8081 / 22.76 | element 6 |
| 11 | -27.1812 | 0.45 | air |  |
| 12 | -20.6629 | 0.85 | 1.7725 / 49.6 | element 7 |
| 13 | 60.2134 | d13 | air |  |
| 14 | infinity | 0.1 | air | stop |
| 15 | 19.1988 | 2.3 | 1.603 / 65.44 | element 8 |
| 16 | -36.1506 | 0.23 | air |  |
| 17 | 20.2585 | 2.52 | 1.51633 / 64.14 | element 9 |
| 18 | -21.0481 | 0.8 | 1.85026 / 32.34 | element 10 |
| 19 | -194.809 | 1.91 | air |  |
| 20 | -12.9724 | 1 | 1.80139 / 45.45 | element 11 |
| 21 | -63.0659 | d21 | air | asphere |
| 22 | 19.4562 | 3.5 | 1.61881 / 63.85 | element 12 |
| 23 | -21.1844 | 0.5 | air | asphere |
| 24 | 64.9068 | 0.8 | 1.7725 / 49.6 | element 13 |
| 25 | 8.862 | 2.95 | 1.603 / 65.44 | element 14 |
| 26 | 80.4025 | d26 | air |  |
| 27 | infinity | 1 | 1.5168 / 64.12 |  |
| 28 | infinity | 1.5 | air |  |
| 29 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 30 | infinity | 0.4 | air |  |
| 31 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.1919 | -2.0772E-05 | -3.4885E-07 | 4.1544E-09 | -9.2312E-11 |
| 21 | 6.2797 | -1.3863E-04 | -1.2499E-06 | 1.7711E-08 | -1.3519E-10 |
| 23 | -5.6773 | 1.3338E-04 | 1.1314E-06 | -1.6398E-08 | 9.6931E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.46 | mm | 0.0418 | printed | lens table of Example 13 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 21.44 | mm | 0.0858 | printed | lens table of Example 13 in text.md |
| ih_1 | image height of the chief ray, magnitude | 40.57 deg, position 1 | 8.5 | mm | 0.17 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 15.92 | mm | 0.0637 | printed | lens table of Example 13 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.16 | mm | 0.113 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 37.76 | mm | 0.151 | printed | lens table of Example 13 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 43.58 | mm | 0.174 | printed | lens table of Example 13 in text.md |
| f_4 | focal length | position 4 | 109.66 | mm | 0.439 | printed | lens table of Example 13 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 55.36 | mm | 0.221 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
