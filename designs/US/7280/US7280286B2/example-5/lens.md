# Zoom lens, 18 elements, 18.5 to 131 mm, f/3.6 to 5.9

- lens: US7280286B2/example-5
- source: US7280286B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 131
- f_number: 3.6 to 5.9
- half_field_deg: 40.35 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 18 elements and 2
aspheric surfaces. The focal length is 18.5 to 131 mm at f/3.6 to 5.9, with a half field of 40.35 to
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

| position | focal length | F-number | half field (deg) | d5 | d14 | s14 | d19 | d23 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 40.35 | 2.1 | 20.59 | 20.09 | 2.71 | 12.09 | 38.001024 |
| 2 | 50 | 4.9 | 16.05 | 25.6 | 8.89 | 8.39 | 10.13 | 4.67 | 54.31016 |
| 3 | 131 | 5.9 | 6.35 | 49.66 | 2.5 | 2 | 13.8 | 1 | 67.964235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 212.4279 | 2 | 1.801 / 35 | element 1 |
| 2 | 52.1789 | 8.3 | 1.48749 / 70.5 | element 2 |
| 3 | -424.8582 | 0.1 | air |  |
| 4 | 55.4289 | 5.5 | 1.6968 / 55.5 | element 3 |
| 5 | 563.3093 | d5 | air |  |
| 6 | 94.6395 | 0.15 | 1.55389 / 38.1 | element 4, asphere |
| 7 | 74.8101 | 1.2 | 1.7725 / 49.6 | element 5 |
| 8 | 13.6287 | 6.5 | air |  |
| 9 | -36.1189 | 1 | 1.79952 / 42.2 | element 6 |
| 10 | 42.8459 | 0.1 | air |  |
| 11 | 28.7346 | 4.8 | 1.84666 / 23.8 | element 7 |
| 12 | -32.5961 | 0.8 | air |  |
| 13 | -22.0137 | 1 | 1.7859 / 44.2 | element 8 |
| 14 | -176.4859 | d14 | air |  |
| 15 | 72.9747 | 2.7 | 1.62041 / 60.3 | element 9 |
| 16 | -29.6905 | 0.1 | air |  |
| 17 | 24.719 | 3.6 | 1.48749 / 70.5 | element 10 |
| 18 | -30.6554 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | -1410.7071 | d19 | air |  |
| 20 | -33.1023 | 1 | 1.7725 / 49.6 | element 12 |
| 21 | 24.9298 | 0.07 | air |  |
| 22 | 25.2016 | 2.3 | 1.80518 / 25.4 | element 13 |
| 23 | 175.5103 | d23 | air |  |
| 24 | 74.5356 | 5.1 | 1.49782 / 82.6 | element 14 |
| 25 | -22.6485 | 0.1 | air |  |
| 26 | 74.8572 | 4.6 | 1.49782 / 82.6 | element 15 |
| 27 | -28.0702 | 1 | 1.7725 / 49.6 | element 16 |
| 28 | -34.9408 | 0.05 | 1.55389 / 38.1 | element 17 |
| 29 | -33.2769 | 1 | air | asphere |
| 30 | -28.9921 | 1.2 | 1.801 / 35 | element 18 |
| 31 | -120.4819 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.151E-05 | -2.4512E-08 | 2.7675E-11 | 1.3077E-13 |
| 29 | 0 | 1.2549E-05 | 3.1756E-08 | -1.5401E-10 | 6.7304E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text puts the stop 0.5 mm in front of the first surface of the third lens group, surface 15,
  and it moves with that group.
