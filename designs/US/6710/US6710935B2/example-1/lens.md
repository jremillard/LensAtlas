# Zoom lens, 8 elements, 38.999 to 120.865 mm, f/5.42 to 12.97

- lens: US6710935B2/example-1
- source: US6710935B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.999 to 120.865
- f_number: 5.42 to 12.97
- half_field_deg: 28.2 to 10.0
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and camera using the same".
It has 8 elements and 4 aspheric surfaces. The focal length is 38.999 to 120.865 mm at f/5.42 to
12.97, with a half field of 28.2 to 10.0 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 38.999 | 5.42 | 28.2 | 3.05 | 10.59 | 8.657889 |
| 2 | 66.097 | 8.23 | 17.6 | 7.08 | 5.96 | 24.022856 |
| 3 | 120.865 | 12.97 | 10.0 | 11.8 | 2.11 | 52.623995 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.753 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | -58.685 | 0.2 | air |  |
| 3 | 18.954 | 3.13 | 1.497 / 81.54 | element 2 |
| 4 | -175.01 | d4 | air |  |
| 5 | -17.648 | 1 | 1.801 / 34.97 | element 3 |
| 6 | 26.484 | 0.25 | air |  |
| 7 | 12.283 | 3.7 | 1.60342 / 38.03 | element 4 |
| 8 | -9.396 | 1 | 1.788 / 47.37 | element 5 |
| 9 | -69.229 | 0.2 | air |  |
| 10 | 68.72 | 2.53 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -12.673 | 1.45 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | -61.346 | 2.43 | 1.58423 / 30.49 | element 7, asphere |
| 14 | -61.935 | 3.99 | air | asphere |
| 15 | -9.2 | 1.5 | 1.741 / 52.64 | element 8 |
| 16 | -43.582 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.28617E-05 | -3.74137E-06 | 1.90958E-07 | 1.72012E-08 | -7.71287E-10 |
| 11 | 0 | 1.66371E-04 | 4.04733E-06 | -1.14633E-06 | 1.09538E-07 | -3.09243E-09 |
| 13 | 0 | 2.52886E-05 | -7.48358E-06 | 3.9419E-07 | -6.86191E-09 | 4.68976E-11 |
| 14 | 0 | -1.25627E-04 | -3.34252E-06 | 1.26198E-07 | -1.60792E-09 | 9.54042E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.999 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 66.097 | mm | 0.264 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 120.865 | mm | 0.483 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.66 | mm | 0.036 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.04 | mm | 0.0962 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.72 | mm | 0.211 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
