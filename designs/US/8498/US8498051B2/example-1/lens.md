# Zoom lens, 17 elements, 7.35 to 74.5 mm, f/3.61 to 5.57

- lens: US8498051B2/example-1
- source: US8498051B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.35 to 74.5
- f_number: 3.61 to 5.57
- half_field_deg: 39.4 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for forming an image". It has 17 elements and 3 aspheric surfaces. The focal length is 7.35 to 74.5
mm at f/3.61 to 5.57, with a half field of 39.4 to 4.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d23 | d31 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.35 | 3.61 | 39.4 | 1.2149 | 13.8535 | 3.1393 | 2.5024 | 1.853725 |
| 2 | 26.7 | 5.24 | 12 | 15.5469 | 4.0637 | 1.7824 | 17.9978 | 1.853877 |
| 3 | 74.5 | 5.57 | 4.4 | 29.0559 | 0.9995 | 1.3411 | 20.154 | 1.854351 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.0197 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 29.4875 | 7.5 | 1.49782 / 82.52 | element 2 |
| 3 | -1140.2527 | 0.1 | air |  |
| 4 | 28.3176 | 4 | 1.603001 / 65.44 | element 3 |
| 5 | 145 | d5 | air |  |
| 6 | 70 | 1 | 1.773766 / 47.17 | element 4 |
| 7 | 6.6128 | 3.5 | air | asphere |
| 8 | -21.1315 | 0.9 | 1.816 / 46.62 | element 5 |
| 9 | 27.6417 | 0.1 | air |  |
| 10 | 13.4784 | 3 | 1.84666 / 23.78 | element 6 |
| 11 | -16.7052 | 0.4 | air |  |
| 12 | -12.6581 | 0.9 | 1.816 / 46.62 | element 7 |
| 13 | 44.0118 | d13 | air |  |
| 14 | infinity | 0.4 | air | stop |
| 15 | 12.5722 | 2 | 1.603001 / 65.44 | element 8 |
| 16 | -31.9297 | 0.1 | air |  |
| 17 | 16.7784 | 2 | 1.49782 / 82.52 | element 9 |
| 18 | -12.2167 | 0.8 | 1.755199 / 27.51 | element 10 |
| 19 | infinity | 1.5 | air |  |
| 20 | -24.4716 | 0.9 | 1.773766 / 47.17 | element 11, asphere |
| 21 | 11.8063 | 1.4 | 1.805181 / 25.42 | element 12 |
| 22 | 37.9222 | 1 | air |  |
| 23 | infinity | d23 | air |  |
| 24 | 17.006 | 2.2 | 1.6935 / 53.2 | element 13 |
| 25 | -20.8111 | 0.1 | air | asphere |
| 26 | 19.28 | 2 | 1.48749 / 70.23 | element 14 |
| 27 | -14.6984 | 0.9 | 1.804398 / 39.58 | element 15 |
| 28 | 23.2799 | 8 | air |  |
| 29 | 26.8129 | 2.2 | 1.48749 / 70.23 | element 16 |
| 30 | -38.5349 | 0.9 | 1.749504 / 35.33 | element 17 |
| 31 | -249.6411 | d31 | air |  |
| 32 | infinity | 2 | 1.54437 / 70.51 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -3.2233E-05 | -2.7454E-06 | 8.2135E-08 | -3.2172E-09 |
| 20 | 2.3604 | 3.78E-05 | 1.0338E-06 | 7.3947E-08 | -5.6406E-09 |
| 25 | -1.7362 | 1.3086E-04 | 1.6933E-06 | -7.4165E-08 | 1.7337E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.35 | mm | 0.0294 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.85 | mm | 0.0074 | printed | lens table of Table 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.4 deg, position 1 | 5.7 | mm | 0.114 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 26.7 | mm | 0.107 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.85 | mm | 0.0134 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 74.5 | mm | 0.298 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.85 | mm | 0.0372 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
