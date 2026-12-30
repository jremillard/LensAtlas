# Zoom lens, 13 elements, 3.998 to 45.875 mm, f/1.84 to 2.86

- lens: US8730587B2/example-4
- source: US8730587B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.998 to 45.875
- f_number: 1.84 to 2.86
- half_field_deg: 38.5 to 3.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 3.998 to 45.875 mm at f/1.84
to 2.86, with a half field of 38.5 to 3.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 3.99831 | 1.8421 | 38.5 | 0.7 | 32.484 | 16.30236 | 2.73164 |
| 2 | 13.5319 | 2.2119 | 12.4 | 20.57107 | 12.62172 | 10.74618 | 8.24682 |
| 3 | 45.8752 | 2.8553 | 3.7 | 31.58374 | 1.60026 | 5.55462 | 13.47938 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.4312 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 34.2144 | 8.9948 | 1.48749 / 70.23 | element 2 |
| 3 | 642.8284 | 0.15 | air |  |
| 4 | 33.1748 | 5.1517 | 1.72916 / 54.68 | element 3 |
| 5 | 95.8748 | d5 | air |  |
| 6 | 400 | 1.1 | 1.72916 / 54.68 | element 4 |
| 7 | 7.0807 | 4.2788 | air |  |
| 8 | 43 | 1.1 | 1.53368 / 55.9 | element 5, asphere |
| 9 | 17.1612 | 1.6669 | air | asphere |
| 10 | -15.8946 | 0.85 | 1.59282 / 68.63 | element 6 |
| 11 | 265.2395 | 2.2 | 1.94595 / 17.98 | element 7 |
| 12 | -29.1259 | d12 | air |  |
| 13 | infinity | 0.7 | air | stop |
| 14 | 13.481 | 3.2 | 1.53368 / 55.9 | element 8, asphere |
| 15 | -18.6665 | 0.15 | air | asphere |
| 16 | 181.9738 | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | 20.3665 | d17 | air |  |
| 18 | 20.6599 | 3.4 | 1.72342 / 37.95 | element 10 |
| 19 | -33.9741 | 0.15 | air |  |
| 20 | 16.2761 | 3.8 | 1.58313 / 59.38 | element 11 |
| 21 | -16.2761 | 0.7 | 1.80518 / 25.42 | element 12 |
| 22 | 15.819 | d22 | air |  |
| 23 | -100 | 1.6 | 1.53368 / 55.9 | element 13, asphere |
| 24 | -13.807 | 2.7 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.3 | air |  |
| 27 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -4.4787E-04 | 7.3678E-06 | -4.4682E-08 |
| 9 | 0 | -7.1046E-04 | 8.7428E-06 | -1.1765E-07 |
| 14 | 0 | -8.2921E-05 | 6.5431E-08 | 0 |
| 15 | 0 | 7.9777E-05 | 0 | 0 |
| 23 | 0 | -4.8081E-04 | 8.0925E-06 | 1.095E-07 |
| 24 | 0 | 2.9366E-05 | 5.2804E-06 | 1.969E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.99831 | mm | 0.016 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53091 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 3 | mm | 0.06 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13.5319 | mm | 0.0541 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53091 | mm | 0.00677 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 45.8752 | mm | 0.184 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53091 | mm | 0.0229 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
