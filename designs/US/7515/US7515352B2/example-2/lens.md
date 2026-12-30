# Zoom lens, 13 elements, 6.51 to 30.717 mm, f/3.6 to 4.47

- lens: US7515352B2/example-2
- source: US7515352B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.51 to 30.717
- f_number: 3.6 to 4.47
- half_field_deg: 31.67 to 6.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical device using
thereof". It has 13 elements and 4 aspheric surfaces. The focal length is 6.51 to 30.717 mm at f/3.6
to 4.47, with a half field of 31.67 to 6.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d15 | d21 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.51005 | 3.6 | 31.67 | 1.2007 | 12.28671 | 8.98726 | 2.99322 | 0.69976 |
| 2 | 17.7513 | not given | 11.76 | 8.2833 | 5.20438 | 3.72651 | 8.25388 | 0.700014 |
| 3 | 30.7166 | 4.47 | 6.83 | 12.28707 | 1.20026 | 3.98924 | 7.99128 | 0.700231 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.1465 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 11.5504 | 3 | air |  |
| 3 | infinity | 6 | 1.804 / 46.57 |  |
| 4 | infinity | 0 | 1.804 / 46.57 |  |
| 5 | infinity | 6 | 1.804 / 46.57 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 264.1434 | 2.1 | 1.62263 / 58.19 | element 2 |
| 8 | -20.7136 | 0.2 | air | asphere |
| 9 | 16.0315 | 2.2 | 1.49782 / 82.56 | element 3 |
| 10 | -85.2611 | d10 | air |  |
| 11 | -25.3286 | 0.8 | 1.8208 / 42.71 | element 4 |
| 12 | 9.4152 | 1.1 | air | asphere |
| 13 | -9.9778 | 0.8 | 1.754998 / 52.32 | element 5 |
| 14 | 10.3391 | 1.8 | 1.84666 / 23.78 | element 6 |
| 15 | -22.0842 | d15 | air |  |
| 16 | infinity | 0.2 | air | stop |
| 17 | 7.5735 | 2.2 | 1.62263 / 58.19 | element 7 |
| 18 | -33.3358 | 0.2 | air | asphere |
| 19 | 7.1359 | 2.3 | 1.603001 / 65.44 | element 8 |
| 20 | -8.5676 | 0.8 | 1.882997 / 40.76 | element 9 |
| 21 | 5.4802 | d21 | air |  |
| 22 | 7.4365 | 2.7 | 1.51633 / 64.06 | element 10 |
| 23 | -19.2699 | 0.2 | air | asphere |
| 24 | 11.1202 | 2.8 | 1.49782 / 82.56 | element 11 |
| 25 | -6.9958 | 0.8 | 1.882997 / 40.76 | element 12 |
| 26 | 7.4978 | 0.9 | air |  |
| 27 | 8.616 | 1.8 | 1.48749 / 70.23 | element 13 |
| 28 | 466.7448 | d28 | air |  |
| 29 | infinity | 1.65 | 1.54437 / 70.51 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 2.5552 | 2.4624E-05 | 1.1575E-07 | 9.2219E-10 | -5.3632E-12 |
| 12 | -2.9594 | 3.2752E-04 | 0 | 0 | 0 |
| 18 | -13.365 | 6.2771E-05 | -1.8481E-06 | -1.9374E-08 | 0 |
| 23 | -70.5093 | -1.0413E-03 | 7.5063E-05 | -3.539E-06 | 7.1082E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.51005 | mm | 0.026 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 17.7513 | mm | 0.071 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 30.7166 | mm | 0.123 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
