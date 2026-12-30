# Zoom lens, 12 elements, 6.048 to 29.958 mm, f/3.62 to 5.9

- lens: US8446678B2/example-2
- source: US8446678B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.048 to 29.958
- f_number: 3.62 to 5.9
- half_field_deg: 36.8 to 18.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 12 elements and 7 aspheric surfaces. The focal
length is 6.048 to 29.958 mm at f/3.62 to 5.9, with a half field of 36.8 to 18.4 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.048 | 3.6236 | 36.8 | 0.69996 | 8.68986 | 6.41501 | 4.02302 | 4.97272 |
| 2 | 13.53592 | 4.0642 | 18.4 | 5.50353 | 3.88513 | 5.12517 | 4.25448 | 6.00781 |
| 3 | 29.95806 | 5.9 | 18.4 | 7.99299 | 1.39688 | 1.19915 | 12.71186 | 1.49982 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.7076 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 13.068 | 1.7 | air |  |
| 3 | infinity | 9.8 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 35.2628 | 2.2 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -25.7069 | 0.15 | air |  |
| 7 | 18.3036 | 1.8 | 1.8061 / 40.92 | element 3 |
| 8 | -148.8809 | d8 | air |  |
| 9 | -28.2459 | 0.5 | 1.816 / 46.62 | element 4 |
| 10 | 11.7462 | 0.9 | air |  |
| 11 | -15.5515 | 0.5 | 1.73 / 16.5 | element 5, asphere |
| 12 | -6.7295 | 0.6 | 1.6935 / 53.21 | element 6, asphere |
| 13 | 108.387 | d13 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 6.2601 | 2.5 | 1.83481 / 42.71 | element 7, asphere |
| 16 | -19.9479 | 0.15 | air | asphere |
| 17 | 11.7692 | 1.6 | 1.6968 / 55.53 | element 8 |
| 18 | -22.5257 | 0.5 | 2.00069 / 25.46 | element 9 |
| 19 | 4.5015 | d19 | air |  |
| 20 | 9.2714 | 1.6 | 1.5254 / 56.25 | element 10, asphere |
| 21 | 29.6154 | d21 | air |  |
| 22 | 72.3506 | 0.6 | 2.14352 / 17.77 | element 11 |
| 23 | 11.1612 | 2 | 1.51633 / 64.14 | element 12 |
| 24 | -17.0899 | 0.6 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4994 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.3222 | 8.2067E-06 | 7.9299E-08 | -6.6598E-10 |
| 11 | -0.1881 | 1.0254E-04 | -8.9315E-05 | 4.8255E-06 |
| 12 | -0.3428 | -1.7797E-04 | 3.3674E-06 | 0 |
| 13 | -0.1944 | 3.5521E-05 | -8.4873E-05 | 5.2852E-06 |
| 15 | -0.5903 | 6.5968E-05 | -7.8382E-06 | 1.8797E-06 |
| 16 | -0.7555 | 6.728E-04 | -1.7143E-05 | 2.7781E-06 |
| 20 | -0.7057 | -4.2663E-06 | 5.2093E-06 | -1.6788E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.048 | mm | 0.0242 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49939 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 36.8 deg, position 1 | 3.84 | mm | 0.0768 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.53592 | mm | 0.0541 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52254 | mm | 0.00677 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 29.95806 | mm | 0.12 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49908 | mm | 0.015 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
