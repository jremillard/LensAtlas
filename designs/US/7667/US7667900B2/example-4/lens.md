# Zoom lens, 5 elements, 3.5 to 12.7 mm, f/3.11 to 5.45

- lens: US7667900B2/example-4
- source: US7667900B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5 to 12.7
- f_number: 3.11 to 5.45
- half_field_deg: 42.95 to 13.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 5 elements and 3 aspheric surfaces. The focal length is 3.5 to 12.7 mm at f/3.11 to
5.45, with a half field of 42.95 to 13.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.5 | 3.11 | 42.95 | 17.60255 | 5.91156 | 0.052883 |
| 2 | 7.7 | 4.17 | 21.5 | 4.39471 | 9.10356 | 0.052818 |
| 3 | 12.7 | 5.45 | 13.35 | 0.06142 | 12.90356 | 0.05275 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.1102 | 0.912 | 1.85135 / 40.1 | element 1 |
| 2 | 4.2784 | 2.112 | air | asphere |
| 3 | 9.4772 | 2 | 1.808095 / 22.76 | element 2 |
| 4 | 49.5757 | d4 | air |  |
| 5 | 3.4894 | 1.8 | 1.58913 / 61.18 | element 3, asphere |
| 6 | -32.6621 | 0.3 | air | asphere |
| 7 | 8.7985 | 0.84 | 1.84666 / 23.78 | element 4 |
| 8 | 2.9115 | 0.5 | air |  |
| 9 | 7.9621 | 1.1 | 1.548141 / 45.79 | element 5 |
| 10 | -22.8424 | d10 | air |  |
| 11 | infinity | 0.4 | 1.54437 / 70.51 |  |
| 12 | infinity | 0.365 | air |  |
| 13 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.91 | 2.6564E-04 | -2.3817E-06 | -1.0604E-07 | 1.8327E-09 |
| 5 | -2.2552 | 4.3308E-03 | -1.1318E-04 | 3.9928E-06 | 4.222E-08 |
| 6 | 6.062 | -3.3172E-05 | 8.4789E-05 | 1.7734E-06 | -1.8999E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.05297 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 7.7 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.05297 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 12.7 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.05297 | mm | 0.00635 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the lens table does not have it. The text says that it is next to the object side of the
  third lens, without a distance, so the first surface of that lens is taken.
