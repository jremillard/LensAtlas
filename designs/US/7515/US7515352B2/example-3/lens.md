# Zoom lens, 13 elements, 6.51 to 30.717 mm, f/3.61 to 4.49

- lens: US7515352B2/example-3
- source: US7515352B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.51 to 30.717
- f_number: 3.61 to 4.49
- half_field_deg: 31.67 to 6.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical device using
thereof". It has 13 elements and 4 aspheric surfaces. The focal length is 6.51 to 30.717 mm at
f/3.61 to 4.49, with a half field of 31.67 to 6.83 degrees. The table gives 3 positions.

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
| 1 | 6.51005 | 3.61 | 31.67 | 1.1995 | 12.28609 | 8.98739 | 2.97987 | 0.699706 |
| 2 | 17.7513 | not given | 11.76 | 8.2821 | 5.20376 | 3.72664 | 8.24053 | 0.699877 |
| 3 | 30.7166 | 4.49 | 6.83 | 12.28587 | 1.19964 | 3.98937 | 7.97793 | 0.699925 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.0714 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 10.8124 | 3.1 | air |  |
| 3 | infinity | 6 | 1.804 / 46.57 |  |
| 4 | infinity | 0 | 1.804 / 46.57 |  |
| 5 | infinity | 6 | 1.804 / 46.57 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 88.3161 | 2.1 | 1.62263 / 58.19 | element 2 |
| 8 | -20.7757 | 0.2 | air | asphere |
| 9 | 17.3587 | 2.2 | 1.49782 / 82.56 | element 3 |
| 10 | -121.58 | d10 | air |  |
| 11 | -21.8799 | 0.8 | 1.8208 / 42.71 | element 4 |
| 12 | 9.5495 | 1.1 | air | asphere |
| 13 | -10.0479 | 0.8 | 1.754998 / 52.32 | element 5 |
| 14 | 11.2226 | 1.8 | 1.84666 / 23.78 | element 6 |
| 15 | -20.5128 | d15 | air |  |
| 16 | infinity | 0.2 | air | stop |
| 17 | 7.4197 | 2.2 | 1.62263 / 58.19 | element 7 |
| 18 | -32.4532 | 0.2 | air | asphere |
| 19 | 7.3179 | 2.3 | 1.603001 / 65.44 | element 8 |
| 20 | -8.184 | 0.8 | 1.882997 / 40.76 | element 9 |
| 21 | 5.5046 | d21 | air |  |
| 22 | 7.34 | 2.7 | 1.51633 / 64.06 | element 10 |
| 23 | -19.677 | 0.2 | air | asphere |
| 24 | 11.5934 | 2.8 | 1.49782 / 82.56 | element 11 |
| 25 | -7.3626 | 0.8 | 1.882997 / 40.76 | element 12 |
| 26 | 7.6006 | 0.9 | air |  |
| 27 | 8.9259 | 1.8 | 1.48749 / 70.23 | element 13 |
| 28 | 362.069 | d28 | air |  |
| 29 | infinity | 1.65 | 1.54437 / 70.51 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 2.6749 | 2.0272E-05 | 1.3958E-07 | 1.7694E-11 | 8.1589E-12 |
| 12 | -2.9761 | 2.6998E-04 | 0 | 0 | 0 |
| 18 | -16.8053 | 6.8182E-05 | -2.9596E-06 | 2.0711E-08 | 0 |
| 23 | -62.0236 | -8.2358E-04 | 5.9318E-05 | -2.5454E-06 | 4.5046E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.51005 | mm | 0.026 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 17.7513 | mm | 0.071 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 30.7166 | mm | 0.123 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
