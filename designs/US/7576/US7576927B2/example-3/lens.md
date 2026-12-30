# Zoom lens, 7 elements, 6.6 to 31 mm, f/3.9 to 6.22

- lens: US7576927B2/example-3
- source: US7576927B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 31
- f_number: 3.9 to 6.22
- half_field_deg: 31.475 to 7.025
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.6 to 31 mm
at f/3.9 to 6.22, with a half field of 31.475 to 7.025 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 3.9 | 31.475 | 1 | 15.22 | 2.66 | 4.91 |
| 2 | 14.15 | 4.45 | 14.755 | 6.25 | 7.53 | 8.02 | 5.85 |
| 3 | 31 | 6.22 | 7.025 | 12.44 | 1.09 | 13.67 | 7.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.571 | 2.73 | 1.497 / 81.54 | element 1, asphere |
| 2 | -39.71 | d2 | air | asphere |
| 3 | -19.292 | 0.81 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 6.493 | 1.4 | air | asphere |
| 5 | 11.234 | 1.61 | 1.92286 / 20.88 | element 3 |
| 6 | 29.14 | d6 | air |  |
| 7 | infinity | 0.26 | air | stop |
| 8 | 5.949 | 1.75 | 1.63825 / 41.91 | element 4, asphere |
| 9 | -38.576 | 0.12 | air | asphere |
| 10 | 7.439 | 1.9 | 1.72916 / 52.85 | element 5 |
| 11 | -52.207 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 3.776 | d12 | air |  |
| 13 | 22.676 | 2.47 | 1.70154 / 41.24 | element 7 |
| 14 | -19.902 | d14 | air |  |
| 15 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.57 | air |  |
| 17 | infinity | 0.47 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.62733E-05 | 4.81423E-07 | 4.22972E-09 | 1.82176E-11 |
| 2 | 0 | -2.41504E-05 | 1.48012E-06 | -2.2125E-08 | 2.85635E-10 |
| 3 | 0 | 1.71598E-04 | -1.51301E-06 | 5.08264E-09 | 5.24438E-10 |
| 4 | 0 | -3.61635E-04 | 6.81719E-06 | -6.47927E-07 | 1.06089E-08 |
| 8 | 0 | -1.27685E-04 | -6.00544E-05 | 1.3887E-05 | -1.21712E-06 |
| 9 | 0 | 5.38902E-04 | -5.75614E-05 | 1.06642E-05 | -7.48693E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 14.15 | mm | 0.0566 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
