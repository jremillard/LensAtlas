# Zoom lens, 7 elements, 3.768 to 10.589 mm, f/3.07 to 5.34

- lens: US8711488B2/example-2
- source: US8711488B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.768 to 10.589
- f_number: 3.07 to 5.34
- half_field_deg: 30.84 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 7 elements and 9 aspheric
surfaces. The focal length is 3.768 to 10.589 mm at f/3.07 to 5.34, with a half field of 30.84 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 |
|---|---|---|---|---|---|---|
| 1 | 3.768 | 3.066 | 30.84 | 0.95 | 7.6 | 2 |
| 2 | 7.206 | 4.262 | 17.34 | 2.603 | 2.687 | 5.26 |
| 3 | 10.589 | 5.343 | 12 | 0.96 | 1.229 | 8.361 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15 | 0.7 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 6.2 | 1.9 | air | asphere |
| 3 | infinity | 6.5 | 1.6142 / 26 | element 2 |
| 4 | -34 | d4 | air |  |
| 5 | 25.446 | 1 | 1.6142 / 26 | element 3, asphere |
| 6 | -32.666 | 0.35 | air | asphere |
| 7 | -5.622 | 0.5 | 1.618 / 63.4 | element 4 |
| 8 | 22.667 | d8 | air |  |
| 9 | infinity | 0.104 | air | stop |
| 10 | 2.451 | 1.6 | 1.497 / 81.6 | element 5, asphere |
| 11 | -8.507 | 0.1 | air | asphere |
| 12 | 6.878 | 0.52 | 1.585 / 29 | element 6 |
| 13 | 2.677 | d13 | air | asphere |
| 14 | -9.017 | 0.9 | 1.5247 / 56.2 | element 7, asphere |
| 15 | -6.645 | 0.32 | air | asphere |
| 16 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 17 | infinity | 4.0682 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.629552 | -4.002115E-04 | 2.448554E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.516406 | -1.343998E-05 | -3.875597E-06 | 0 | 0 | 0 | 0 | 0 |
| 5 | -83.67098 | -1.835176E-03 | -4.884153E-05 | 0 | 0 | 0 | 0 | 0 |
| 6 | 33.59298 | -3.314266E-03 | -8.647007E-06 | 0 | 0 | 0 | 0 | 0 |
| 10 | -0.7856643 | 2.165646E-03 | 2.123357E-04 | 0 | 0 | 0 | 0 | 0 |
| 11 | -3.363625 | 4.000477E-04 | 1.639557E-04 | 6.355054E-05 | 4.548889E-07 | 0 | 0 | 0 |
| 13 | 0.9898369 | 4.940749E-03 | 1.217016E-03 | 6.793014E-05 | -3.268747E-05 | -2.969065E-05 | -1.586147E-05 | -1.882039E-06 |
| 14 | -4.634063 | -1.656245E-03 | 7.89063E-04 | 0 | 0 | 0 | 0 | 0 |
| 15 | -7.924586 | -5.09076E-03 | 8.182567E-04 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.768 | mm | 0.0151 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.586 | mm | 0.0183 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 7.206 | mm | 0.0288 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 10.589 | mm | 0.0424 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
