# Zoom lens, 10 elements, 6.28 to 21 mm, f/2.68 to 2

- lens: US7227700B2/example-3
- source: US7227700B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 21
- f_number: 2.68 to 2
- half_field_deg: 43.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide zoom lens system". It has 10 elements and 3
aspheric surfaces. The focal length is 6.28 to 21 mm at f/2.68 to 2, with a half field of 43.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d16 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 6.28 | 2.68 | 43.645 | 15.89963 | 11 | 8.79701 | 0.989967 |
| 2 | 11.5 | not given | 21.8225 | 0.34444 | 11 | 17.27888 | 0.989909 |
| 3 | 21 | 2 | 43.645 | 0.3 | 2.57862 | 32.71522 | 0.989757 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.26 | 2.2 | 1.754 / 45.53 | element 1 |
| 2 | 8.2752 | 6.4 | air | asphere |
| 3 | -36.5301 | 1.3 | 1.497 / 81.61 | element 2 |
| 4 | 16.3217 | 2.2 | air |  |
| 5 | 21.407 | 2.7 | 1.85026 / 32.35 | element 3 |
| 6 | 372.1116 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | infinity | 0.5 | air |  |
| 9 | 10.2651 | 2.6 | 1.58332 / 59.1 | element 4, asphere |
| 10 | -74.0767 | 0.6 | air |  |
| 11 | 11.283 | 3 | 1.65844 / 50.88 | element 5 |
| 12 | -13.817 | 0.9 | 1.8044 / 39.59 | element 6 |
| 13 | 7.5054 | 0.9 | air |  |
| 14 | 30.6648 | 0.9 | 1.72342 / 37.95 | element 7 |
| 15 | 8.3512 | 2.6 | 1.497 / 81.61 | element 8 |
| 16 | -19.1954 | d16 | air |  |
| 17 | 15.4428 | 3.9 | 1.60602 / 57.44 | element 9, asphere |
| 18 | -51.213 | 1 | 1.84666 / 23.78 | element 10 |
| 19 | 452.1588 | 1.2232 | air |  |
| 20 | infinity | 1.72 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.764 | air |  |
| 22 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6667 | 1.4126E-05 | 2.1795E-07 | 5.1573E-11 | 1.618E-12 |
| 9 | -0.6167 | 1.6955E-06 | 1.45E-07 | 5.8632E-09 | -4.1977E-11 |
| 17 | 0.2219 | -4.7003E-06 | -1.5328E-07 | 1.0209E-08 | -9.8141E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.645 deg, position 1 | 5.7 | mm | 0.114 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.99 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99 | mm | 0.0105 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
