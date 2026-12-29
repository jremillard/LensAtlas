# Zoom lens, 16 elements, 28.8 to 194 mm, f/2.88

- lens: US6166863A/example-11
- source: US6166863A
- example: Example 11, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 2.88
- half_field_deg: 38.19 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/2.88, with a half field of 38.19 to
6.17 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.88 | 38.19 | 1.2505 | 6.2635 | 49.8206 | 40.0191 | 4.2505 | 38.000499 |
| 2 | 70 | 2.88 | 16.65 | 21.232 | 10.4036 | 24.5159 | 10.1516 | 18.7866 | 54.566236 |
| 3 | 140 | 2.88 | 8.54 | 35.1368 | 11.0036 | 10.0611 | 2.3489 | 11.0495 | 70.108174 |
| 4 | 194 | 2.88 | 6.17 | 40.0476 | 14.3539 | 1.75 | 1.6 | 4.4293 | 77.479713 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.3891 | 1.5 | 1.92286 / 20.88 | element 1 |
| 2 | 75.4719 | 1 | air |  |
| 3 | 76.2996 | 11.3 | 1.59318 / 67.87 | element 2 |
| 4 | -818.7692 | 0.1 | air |  |
| 5 | 69.2981 | 7.1 | 1.7433 / 49.23 | element 3 |
| 6 | 262.979 | d6 | air |  |
| 7 | 854.9644 | 1.2 | 1.81474 / 37.03 | element 4, asphere |
| 8 | 32.9128 | 7.6 | air |  |
| 9 | -130.4347 | 0.9 | 1.8042 / 46.51 | element 5 |
| 10 | 37.5987 | 5.35 | 1.92286 / 20.88 | element 6 |
| 11 | -1383.3263 | d11 | air |  |
| 12 | -50.5204 | 1 | 1.7433 / 49.23 | element 7 |
| 13 | 93.7485 | 2.6 | 1.92286 / 20.88 | element 8 |
| 14 | 894.4541 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 2286.6278 | 3.2 | 1.62041 / 60.35 | element 9 |
| 17 | -88.1322 | 0.1 | air |  |
| 18 | 48.7611 | 9.9 | 1.49782 / 82.52 | element 10 |
| 19 | -51.1368 | 1 | 1.834 / 37.35 | element 11 |
| 20 | -1041.6389 | d20 | air |  |
| 21 | 82.4183 | 8.7 | 1.72 / 50.35 | element 12, asphere |
| 22 | -123.0703 | 3.8 | air |  |
| 23 | 69.0366 | 12 | 1.59318 / 67.87 | element 13 |
| 24 | -52.0987 | 0.1 | air |  |
| 25 | -104.4301 | 1.85 | 1.834 / 37.35 | element 14 |
| 26 | 33.8911 | d26 | air |  |
| 27 | 134.988 | 4.75 | 1.717 / 47.99 | element 15 |
| 28 | -77.2825 | 3.05 | air |  |
| 29 | -45.9111 | 1 | 1.835 / 42.97 | element 16 |
| 30 | -71.0022 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -10 | 8.0005E-07 | -4.431E-10 | 1.0014E-12 | -6.3906E-16 |
| 21 | 0.4831 | -2.9199E-06 | -1.3176E-09 | 3.8082E-13 | -3.2978E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9996 | mm | 0.152 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.5639 | mm | 0.218 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | lens table of Example 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.1035 | mm | 0.28 | printed | lens table of Example 11 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | lens table of Example 11 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 77.4725 | mm | 0.31 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the third and the fourth group.
- In the table of aspheres the patent prints "r" in place of the conical coefficient kappa; the
  value is taken as kappa = 1 + K.
