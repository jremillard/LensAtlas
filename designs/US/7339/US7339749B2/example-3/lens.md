# Zoom lens, 6 elements, 6.45 to 18.59 mm, f/2.81 to 5

- lens: US7339749B2/example-3
- source: US7339749B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 18.59
- f_number: 2.81 to 5
- half_field_deg: 30.437 to 10.746
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation and Olympus Imaging Corp. from the patent "Zoom lens and imaging
system incorporating it". It has 6 elements and 4 aspheric surfaces. The focal length is 6.45 to
18.59 mm at f/2.81 to 5, with a half field of 30.44 to 10.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.45 | 2.81 | 30.437 | 14.91 | 5.32 | 1.97 |
| 2 | 11 | 3.62 | 17.942 | 6.76 | 9.49 | 2.37 |
| 3 | 18.59 | 5 | 10.746 | 2.07 | 17.01 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.89 | 1.4 | 1.8061 / 40.73 | element 1 |
| 2 | 5.884 | 1.98 | air | asphere |
| 3 | 9 | 2.3 | 1.84666 / 23.78 | element 2 |
| 4 | 18.15 | d4 | air |  |
| 5 | infinity | 0.15 | air | stop |
| 6 | 8.475 | 2.1 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -20.31 | 0.15 | air | asphere |
| 8 | 8.249 | 2.6 | 1.72916 / 54.68 | element 4 |
| 9 | -7.548 | 0.7 | 1.64769 / 33.79 | element 5 |
| 10 | 3.99 | d10 | air |  |
| 11 | -200 | 2.2 | 1.52542 / 55.78 | element 6 |
| 12 | -9.29 | d12 | air | asphere |
| 13 | infinity | 0.77 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.8 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.1965 | -4.12E-04 | 1.98E-06 | -1.11E-06 | 4.47E-08 | -1.58E-09 |
| 6 | -0.7733 | -2.12E-04 | 5.3E-06 | -4.89E-08 | 0 | 0 |
| 7 | -0.6596 | 6.71E-05 | 1.08E-05 | -1.91E-07 | 0 | 0 |
| 12 | -0.8453 | 3.05E-04 | -1.03E-05 | 5.34E-07 | -1.39E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.044 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 18.59 | mm | 0.0744 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
