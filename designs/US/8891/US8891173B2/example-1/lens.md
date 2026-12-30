# Zoom lens, 14 elements, 3.13 to 31.29 mm, f/1.85 to 3

- lens: US8891173B2/example-1
- source: US8891173B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.13 to 31.29
- f_number: 1.85 to 3
- half_field_deg: 39.17 to 5.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with the
zoom lens". It has 14 elements and 5 aspheric surfaces. The focal length is 3.13 to 31.29 mm at
f/1.85 to 3, with a half field of 39.17 to 5.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.13 | 1.85 | 39.17 | 0.76 | 32.17 | 9.79 | 1.92 | 3.17 |
| 2 | 4.74 | 2.14 | 32.35 | 5.35 | 16.65 | 16.12 | 2.37 | 7.33 |
| 3 | 31.29 | 3 | 5.48 | 28.69 | 1.24 | 1.81 | 13.32 | 2.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.758 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 34.961 | 6.49 | 1.60311 / 60.6 | element 2 |
| 3 | 521.626 | 0.2 | air |  |
| 4 | 37.597 | 2.89 | 1.7859 / 44.2 | element 3 |
| 5 | 122.714 | d5 | air |  |
| 6 | -1207.244 | 0.9 | 1.804 / 46.6 | element 4 |
| 7 | 8.479 | 2.82 | air |  |
| 8 | 55.316 | 0.8 | 1.7433 / 49.3 | element 5 |
| 9 | 27.826 | 1.08 | air | asphere |
| 10 | -33.365 | 0.8 | 1.7859 / 44.2 | element 6 |
| 11 | 18.979 | 0.3 | air |  |
| 12 | 16.922 | 2 | 1.92286 / 18.9 | element 7 |
| 13 | 194.905 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 13.179 | 3.5 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -54.73 | 5.09 | air | asphere |
| 17 | 16.545 | 0.5 | 1.92286 / 18.9 | element 9 |
| 18 | 9.184 | 1.78 | air |  |
| 19 | 12.635 | 2.44 | 1.6968 / 55.5 | element 10 |
| 20 | -24.112 | d20 | air |  |
| 21 | -33.013 | 0.5 | 1.55332 / 71.7 | element 11, asphere |
| 22 | 8.603 | d22 | air | asphere |
| 23 | 17.584 | 1.26 | 1.59282 / 68.6 | element 12 |
| 24 | 128.726 | 0.3 | air |  |
| 25 | 15.779 | 0.5 | 1.92286 / 18.9 | element 13 |
| 26 | 10.034 | 2.95 | 1.713 / 53.9 | element 14 |
| 27 | -43.61 | 2.5 | air |  |
| 28 | infinity | 1.86 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.15 | air |  |
| 30 | infinity | 0.5 | 1.49 / 70 |  |
| 31 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | -4.196 | -3.07099E-05 | -1.64983E-07 | -1.6013E-10 | -1.43564E-10 | -8.16851E-13 |
| 15 | -2.7837 | 1.5307E-04 | -5.58131E-07 | 2.1783E-08 | 1.04301E-10 | -8.89442E-12 |
| 16 | 3.65082 | 1.23693E-04 | 1.41102E-07 | 9.29048E-09 | -6.61251E-11 | -2.44948E-12 |
| 21 | -85.344 | -4.18488E-05 | 2.3804E-06 | -2.37763E-07 | -2.80011E-09 | 5.1845E-10 |
| 22 | -0.995357 | 4.23761E-04 | -6.51217E-06 | -1.54756E-07 | 8.71311E-09 | 3.65323E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.13 | mm | 0.0125 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 4.74 | mm | 0.019 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 31.29 | mm | 0.125 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
