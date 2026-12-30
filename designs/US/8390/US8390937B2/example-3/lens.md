# Zoom lens, 9 elements, 7.004 to 32.883 mm, f/3.65 to 5.94

- lens: US8390937B2/example-3
- source: US8390937B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.004 to 32.883
- f_number: 3.65 to 5.94
- half_field_deg: 31.9 to 6.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging apparatus and method for
manufacturing zoom lens". It has 9 elements and 3 aspheric surfaces. The focal length is 7.004 to
32.883 mm at f/3.65 to 5.94, with a half field of 31.9 to 6.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.004 | 3.65 | 31.9 | 1.2 | 17.68973 | 5.06505 | 3.15619 | 0.616951 |
| 2 | 14 | 4.29 | 15.85 | 6.44583 | 8.64336 | 7.05421 | 4.65619 | 0.599914 |
| 3 | 32.88298 | 5.94 | 6.75 | 11.21094 | 2.02068 | 16.04619 | 3.65619 | 0.582779 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.3781 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 15.1303 | 3.6 | 1.64 / 60.2 | element 2 |
| 3 | 1360.2495 | d3 | air |  |
| 4 | 856.4488 | 1 | 1.8061 / 40.88 | element 3 |
| 5 | 6.549 | 2.6 | air | asphere |
| 6 | -42.1238 | 0.7 | 1.754998 / 52.32 | element 4 |
| 7 | 20.0242 | 0.2 | air |  |
| 8 | 11.7248 | 1.9 | 1.808095 / 22.76 | element 5 |
| 9 | 136.4165 | d9 | air |  |
| 10 | infinity | 1.5 | air |  |
| 11 | 9.5506 | 1.9 | 1.58913 / 61.18 | element 6, asphere |
| 12 | -18.7188 | 0.2 | air |  |
| 13 | 6.6527 | 2.7 | 1.496999 / 81.54 | element 7 |
| 14 | 16.3792 | 1 | 1.805181 / 25.42 | element 8 |
| 15 | 4.7142 | 1 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 10.2245 | 1.7 | 1.51633 / 64.06 | element 9, asphere |
| 18 | 48.5006 | d18 | air |  |
| 19 | infinity | 0.553 | 1.54437 / 70.51 |  |
| 20 | infinity | 0.513 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.6135 | 2.638E-04 | 4.5816E-06 | 2.6352E-08 | 1.9053E-09 |
| 11 | -0.4533 | -2.2558E-04 | 8.332E-06 | -1.7034E-06 | 1.1403E-07 |
| 17 | 3.2076 | -4.7218E-04 | -1.6094E-05 | 6.4313E-07 | -4.7706E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.004 | mm | 0.028 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.61701 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 32.88298 | mm | 0.132 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.583 | mm | 0.0164 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
