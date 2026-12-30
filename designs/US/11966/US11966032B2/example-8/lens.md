# Zoom lens, 10 elements, 16.46 to 48.5 mm, f/3.56 to 6.36

- lens: US11966032B2/example-8
- source: US11966032B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.46 to 48.5
- f_number: 3.56 to 6.36
- half_field_deg: 42.345 to 15.905
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 10 elements and 5
aspheric surfaces. The focal length is 16.46 to 48.5 mm at f/3.56 to 6.36, with a half field of
42.345 to 15.905 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 16.46 | 3.56 | 42.345 | 23.92 | 5.34 | 3.66 | 10.046711 |
| 2 | 35.04 | 5.35 | 21.27 | 6.4 | 10.17 | 11.54 | 10.056322 |
| 3 | 48.5 | 6.36 | 15.905 | 2 | 13.02 | 16.92 | 10.007829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.2409 | 1.2 | 1.83481 / 42.73 | element 1 |
| 2 | 13.2012 | 0.12 | 1.56093 / 36.64 | element 2 |
| 3 | 11.5762 | 4.97 | air | asphere |
| 4 | 19.9548 | 2.43 | 1.92286 / 20.88 | element 3 |
| 5 | 34.9021 | d5 | air |  |
| 6 | 14.5813 | 0.9 | 1.83441 / 37.28 | element 4, asphere |
| 7 | 9.25 | 3.36 | 1.755 / 52.34 | element 5 |
| 8 | 52.3705 | 1.6 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 11.1735 | 0.7 | 1.95375 / 32.33 | element 6 |
| 11 | 7.6414 | 4 | 1.497 / 81.61 | element 7 |
| 12 | -45.2316 | 1.4 | air |  |
| 13 | 19.2894 | 0.9 | 1.795256 / 45.25 | element 8, asphere |
| 14 | 11.989 | d14 | air |  |
| 15 | -29.6878 | 1 | 1.80139 / 45.46 | element 9, asphere |
| 16 | 56.3004 | d16 | air | asphere |
| 17 | -345.3773 | 4.2 | 1.95375 / 32.33 | element 10 |
| 18 | -32.7802 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 3.80785E-05 | 3.24996E-08 | -7.75872E-11 | -1.57872E-12 |
| 6 | 0 | -1.40463E-05 | -4.76006E-08 | 2.18077E-10 | -1.70904E-11 |
| 13 | 0 | -8.28392E-05 | -8.50079E-07 | 1.22452E-08 | -3.42932E-11 |
| 15 | 0 | -1.28382E-04 | 4.23515E-06 | -9.86336E-08 | 1.12907E-09 |
| 16 | 0 | -8.33049E-05 | 3.48272E-06 | -6.94588E-08 | 6.14665E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.46 | mm | 0.0658 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.05 | mm | 0.0402 | printed | lens table of Example 8 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.345 deg, position 1 | 14.2 | mm | 0.284 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 35.04 | mm | 0.14 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.05 | mm | 0.0402 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.05 | mm | 0.0402 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 13.9133),
  `bf_3` (calculated 10.0078). The patent means something else, or the number was misread.
- Surface 9 is the plane stop. The file had its number, 9, as radius.
