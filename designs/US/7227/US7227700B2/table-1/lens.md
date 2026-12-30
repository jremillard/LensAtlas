# Zoom lens, 10 elements, 6.28 to 21 mm, f/2.67 to 2

- lens: US7227700B2/table-1
- source: US7227700B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 21
- f_number: 2.67 to 2
- half_field_deg: 43.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide zoom lens system". It has 10 elements and 3
aspheric surfaces. The focal length is 6.28 to 21 mm at f/2.67 to 2, with a half field of 43.64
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
| 1 | 6.28 | 2.67 | 43.64 | 15.37846 | 11 | 9.07667 | 0.990091 |
| 2 | 11.5 | not given | 21.82 | 0.3 | 10.52327 | 17.55854 | 0.99017 |
| 3 | 21 | 2 | 43.64 | 0.3 | 2.05746 | 32.99488 | 0.9904 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.1403 | 2 | 1.8047 / 40.95 | element 1 |
| 2 | 8.2723 | 6 | air | asphere |
| 3 | -30.361 | 1.3 | 1.497 / 81.61 | element 2 |
| 4 | 16.4423 | 2 | air |  |
| 5 | 22.2282 | 2.7 | 1.85026 / 32.35 | element 3 |
| 6 | -212.2667 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | infinity | 0.5 | air |  |
| 9 | 10.4486 | 2.6 | 1.60602 / 57.44 | element 4, asphere |
| 10 | -95.3055 | 0.6 | air |  |
| 11 | 11.7898 | 3 | 1.65844 / 50.88 | element 5 |
| 12 | -14.5069 | 0.9 | 1.8044 / 39.59 | element 6 |
| 13 | 8.0271 | 0.9 | air |  |
| 14 | 30.7399 | 0.9 | 1.72342 / 37.95 | element 7 |
| 15 | 7.2443 | 2.6 | 1.497 / 81.61 | element 8 |
| 16 | -18.3656 | d16 | air |  |
| 17 | 14.4548 | 3.6 | 1.60602 / 57.44 | element 9, asphere |
| 18 | -53 | 0.9 | 1.84666 / 23.78 | element 10 |
| 19 | 167.8106 | 0.85672 | air |  |
| 20 | infinity | 2.76 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6945 | 1.0491E-05 | 2.012E-07 | -5.727E-12 | -4.7854E-12 |
| 9 | -0.5922 | -4.7407E-07 | 3.2643E-08 | 1.1549E-08 | -1.9251E-10 |
| 17 | 0.6047 | -1.9841E-05 | -4.0126E-07 | 1.2777E-08 | -1.2553E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.64 deg, position 1 | 5.7 | mm | 0.114 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.99 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99 | mm | 0.0105 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
