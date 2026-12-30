# Zoom lens, 18 elements, 18.5 to 131 mm, f/3.6 to 5.9

- lens: US7280286B2/example-4
- source: US7280286B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 131
- f_number: 3.6 to 5.9
- half_field_deg: 40.4 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 18 elements and 2
aspheric surfaces. The focal length is 18.5 to 131 mm at f/3.6 to 5.9, with a half field of 40.4 to
6.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 14, at the distance s14 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | s14 | d19 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 40.4 | 2.1 | 20.57 | 20.07 | 2.8 | 10.04 | 38.000077 |
| 2 | 50 | 5 | 16.05 | 27.3 | 9.5 | 9 | 8.82 | 4.01 | 52.816594 |
| 3 | 131 | 5.9 | 6.35 | 48.28 | 2.5 | 2 | 11.84 | 1 | 69.752598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.424 | 2 | 1.834 / 37.2 | element 1 |
| 2 | 48.8442 | 9 | 1.49782 / 82.6 | element 2 |
| 3 | -1123.3428 | 0.1 | air |  |
| 4 | 52.8883 | 6.3 | 1.6968 / 55.5 | element 3 |
| 5 | 565.8602 | d5 | air |  |
| 6 | 131.9698 | 0.15 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 87.9798 | 1.2 | 1.804 / 46.6 | element 5 |
| 8 | 13.1453 | 5.98 | air |  |
| 9 | -36.5788 | 1 | 1.804 / 46.6 | element 6 |
| 10 | 42.0417 | 0.1 | air |  |
| 11 | 29.0952 | 4.8 | 1.84666 / 23.8 | element 7 |
| 12 | -37.4707 | 1.05 | air |  |
| 13 | -21.5887 | 1 | 1.788 / 47.4 | element 8 |
| 14 | -63.6197 | d14 | air |  |
| 15 | 50.6723 | 3 | 1.62041 / 60.3 | element 9 |
| 16 | -31.8329 | 0.1 | air |  |
| 17 | 26.8756 | 3.6 | 1.48749 / 70.5 | element 10 |
| 18 | -28.9435 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | -1168.8001 | d19 | air |  |
| 20 | -30.7314 | 1 | 1.788 / 47.4 | element 12 |
| 21 | 21.6618 | 2.2 | 1.80518 / 25.4 | element 13 |
| 22 | 226.2542 | d22 | air |  |
| 23 | 103.7168 | 5 | 1.49782 / 82.6 | element 14 |
| 24 | -21.6146 | 0.1 | air |  |
| 25 | 50.7363 | 5.3 | 1.49782 / 82.6 | element 15 |
| 26 | -22.7721 | 0.8 | 1.7725 / 49.6 | element 16 |
| 27 | -39.4137 | 0.05 | 1.55389 / 38.1 | element 17 |
| 28 | -37.5331 | 1 | air | asphere |
| 29 | -42.2349 | 1.4 | 1.801 / 35 | element 18 |
| 30 | -1000 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.8486E-05 | -5.977E-08 | 1.6277E-10 | -1.7269E-13 |
| 28 | 0 | 1.5159E-05 | 2.6157E-08 | -1.22E-10 | 4.4211E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text puts the stop 0.5 mm in front of the first surface of the third lens group, surface 15,
  and it moves with that group.
