# Zoom lens, 10 elements, 29 to 101 mm, f/3.6 to 5.9

- lens: US6487024B2/example-1
- source: US6487024B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: infinity
- focal_length_mm: 29 to 101
- f_number: 3.6 to 5.9
- half_field_deg: 38.2 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and photographic device equipped
therewith". It has 10 elements and one aspheric surface. The focal length is 29 to 101 mm at f/3.6
to 5.9, with a half field of 38.2 to 12.05 degrees. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d5 | d17 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 29 | 3.6 | 38.2 | 55.05897 | 0.98883 | 44.819727 |
| 2 | infinity | 50 | not given | not given | 23.1969 | 6.53283 | 57.755940 |
| 3 | infinity | 101 | 5.9 | 12.05 | 0.97908 | 19.99683 | 89.172680 |
| 4 | 818.2334 | not given | not given | not given | 57.93253 | 0.98883 | 44.825445 |
| 5 | 1448.234 | not given | not given | not given | 24.86356 | 6.53283 | 57.761648 |
| 6 | 2978.2628 | not given | not given | not given | 1.80415 | 19.99683 | 89.178390 |
| 7 | 290.6983 | not given | not given | not given | 62.35897 | 0.98883 | 44.857012 |
| 8 | 290.6983 | not given | not given | not given | 30.4969 | 6.53283 | 57.866893 |
| 9 | 290.6983 | not given | not given | not given | 8.27908 | 19.99683 | 89.626585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.8307 | 2 | 1.794997 / 45.3 | element 1 |
| 2 | 23.6 | 0.5 | 1.55307 / 38.73 | element 2 |
| 3 | 18.8225 | 10.25 | air | asphere |
| 4 | 37.7566 | 5.5 | 1.84666 / 23.78 | element 3 |
| 5 | 80.1526 | d5 | air |  |
| 6 | 35.0421 | 4.2 | 1.518601 / 69.98 | element 4 |
| 7 | -383.9328 | 0.1 | air |  |
| 8 | 23.996 | 6.6 | 1.6968 / 55.52 | element 5 |
| 9 | -63.1701 | 1.1 | 1.834 / 37.17 | element 6 |
| 10 | 47.6092 | 4 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 69.9519 | 1.1 | 1.834 / 37.17 | element 7 |
| 13 | 14.2281 | 3.5 | 1.5168 / 64.1 | element 8 |
| 14 | 19.8785 | 0.8 | air |  |
| 15 | 26.6397 | 5 | 1.53172 / 48.87 | element 9 |
| 16 | -29.1126 | 1 | 1.6516 / 58.54 | element 10 |
| 17 | -58.3156 | d17 | air |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.


| surface | A14 |
|---|---|
| 3 | -1.4018E-18 |

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.3394 | -1.1789E-05 | -2.8627E-06 | -8.0588E-07 | 2.5291E-08 | 2.3042E-11 | -5.0596E-13 | 1.3243E-15 | -1.4018E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | lens table of Example 1 in text.md |
| bf_4 | paraxial image distance from the last surface | position 4 | 44.82514 | mm | 0.179 | printed | lens table of Example 1 in text.md |
| bf_5 | paraxial image distance from the last surface | position 5 | 57.76113 | mm | 0.231 | printed | lens table of Example 1 in text.md |
| bf_6 | paraxial image distance from the last surface | position 6 | 89.17712 | mm | 0.357 | printed | lens table of Example 1 in text.md |
| bf_7 | paraxial image distance from the last surface | position 7 | 44.8567 | mm | 0.179 | printed | lens table of Example 1 in text.md |
| bf_8 | paraxial image distance from the last surface | position 8 | 57.86637 | mm | 0.231 | printed | lens table of Example 1 in text.md |
| bf_9 | paraxial image distance from the last surface | position 9 | 89.62531 | mm | 0.359 | printed | lens table of Example 1 in text.md |
| magnification_4 | magnification | position 4 | -0.03333 |  | 0.00083 | printed | lens table of Example 1 in text.md |
| magnification_5 | magnification | position 5 | -0.03333 |  | 0.00083 | printed | lens table of Example 1 in text.md |
| magnification_6 | magnification | position 6 | -0.03333 |  | 0.00083 | printed | lens table of Example 1 in text.md |
| magnification_7 | magnification | position 7 | -0.08468 |  | 0.0021 | printed | lens table of Example 1 in text.md |
| magnification_8 | magnification | position 8 | -0.146 |  | 0.0037 | printed | lens table of Example 1 in text.md |
| magnification_9 | magnification | position 9 | -0.29492 |  | 0.0074 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed magnifications of the near settings are 0.2 to 2 % smaller than in the trace. The
  printed distances and image positions fit each other.
- The last space is the one behind a fixed stop that keeps stray light out. It has no other effect.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.