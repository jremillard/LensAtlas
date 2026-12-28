# Zoom lens, 10 elements, 14.34 to 41.27 mm, f/2.9 to 4.9

- lens: US9823452B2/example-6
- source: US9823452B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.34 to 41.27
- f_number: 2.9 to 4.9
- half_field_deg: 40.45 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 6 aspheric surfaces. The focal length is 14.34 to 41.27 mm at f/2.9 to
4.9, with a half field of 40.45 to 15.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 14.34 | 2.9 | 40.45 | 6.5 | 13.05 | 3.79 | 5.89 |
| 2 | 24.04 | 3.5 | 25.2 | 9 | 4.82 | 3.86 | 14.58 |
| 3 | 41.27 | 4.9 | 15.2 | 5.1 | 1 | 3.35 | 28.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.067 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 12.6 | 7 | air |  |
| 3 | -108.026 | 1.5 | 1.55332 / 71.68 | element 2, asphere |
| 4 | 57.743 | 1 | air | asphere |
| 5 | 54.274 | 2.3 | 1.84666 / 23.78 | element 3 |
| 6 | -102.209 | d6 | air |  |
| 7 | -16.415 | 1.2 | 1.883 / 40.76 | element 4 |
| 8 | -30.815 | d8 | air |  |
| 9 | 12.026 | 4.3 | 1.59282 / 68.63 | element 5, asphere |
| 10 | -42.78 | 1.21 | air | asphere |
| 11 | infinity | 3.02 | air | stop |
| 12 | 30.924 | 3.27 | 1.497 / 81.54 | element 6 |
| 13 | -10.731 | 1 | 1.90366 / 31.32 | element 7 |
| 14 | 167.798 | 1 | air |  |
| 15 | 50.33 | 1.7 | 1.65844 / 50.88 | element 8 |
| 16 | -456.178 | d16 | air |  |
| 17 | 120.257 | 3.2 | 1.84666 / 23.78 | element 9 |
| 18 | -36.841 | 3.59 | air |  |
| 19 | -8.537 | 1.5 | 1.59201 / 67.02 | element 10, asphere |
| 20 | -25.34 | d20 | air | asphere |
| 21 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.42284E-05 | 0 | 0 |
| 4 | 0 | -7.77258E-05 | -8.33187E-08 | 0 |
| 9 | 0 | -3.85571E-05 | -6.46107E-08 | -3.72144E-10 |
| 10 | 0.225 | 3.04551E-05 | -3.1916E-08 | 3.59046E-10 |
| 19 | 0 | -7.60348E-05 | 1.75366E-06 | 0 |
| 20 | 0 | -8.01999E-05 | 1.29455E-06 | -1.02918E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.34 | mm | 0.0574 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.45 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 24.04 | mm | 0.0962 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 41.27 | mm | 0.165 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
