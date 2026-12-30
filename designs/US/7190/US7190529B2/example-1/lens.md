# Zoom lens, 11 elements, 4.3 to 46.1 mm, f/2.8 to 3.7

- lens: US7190529B2/example-1
- source: US7190529B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 46.1
- f_number: 2.8 to 3.7
- half_field_deg: 38.746 to 4.137
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 11 elements and 5 aspheric
surfaces. The focal length is 4.3 to 46.1 mm at f/2.8 to 3.7, with a half field of 38.746 to 4.137
degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.3 | 2.8 | 38.746 | 0.52 | 12.68 | 11.03 | 1.28 | 3.74 |
| 2 | 14.1 | 3.22 | 13.309 | 11.3 | 1.5 | 5.21 | 3.77 | 7.06 |
| 3 | 46.1 | 3.7 | 4.137 | 20.87 | 1.5 | 0.8 | 13.25 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.642 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 22.802 | 5.27 | 1.48749 / 70.23 | element 2 |
| 3 | 149.923 | 0.5 | air |  |
| 4 | 24.507 | 3.75 | 1.816 / 46.62 | element 3 |
| 5 | 77.798 | d5 | air |  |
| 6 | 59.073 | 1 | 1.883 / 40.76 | element 4 |
| 7 | 6.314 | 3.63 | air |  |
| 8 | -22.442 | 0.9 | 1.58913 / 61.14 | element 5 |
| 9 | 10.5 | 1.35 | air |  |
| 10 | 24.01 | 2.27 | 1.84666 / 23.78 | element 6, asphere |
| 11 | -34.261 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.04 | 2.35 | 1.58913 / 61.14 | element 7, asphere |
| 14 | 16.335 | 0.57 | air | asphere |
| 15 | 13.98 | 3.17 | 1.84666 / 23.78 | element 8 |
| 16 | 6.427 | 5.3 | 1.497 / 81.54 | element 9 |
| 17 | -9.694 | 1.47 | air |  |
| 18 | -5.411 | 0.9 | 1.801 / 34.97 | element 10 |
| 19 | -8.902 | d19 | air |  |
| 20 | 14.75 | 2.51 | 1.497 / 81.54 | element 11, asphere |
| 21 | -32.761 | d21 | air | asphere |
| 22 | infinity | 0.85 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.3769E-04 | -1.88394E-06 | 6.44842E-08 | 3.84823E-11 |
| 13 | 0 | -1.03572E-04 | 4.50736E-06 | -6.15535E-08 | 1.98305E-09 |
| 14 | 0 | 2.12683E-04 | 6.83635E-06 | 9.9251E-08 | 9.64797E-10 |
| 20 | 0 | 2.9427E-04 | -2.25339E-05 | 2.47146E-06 | -6.19183E-08 |
| 21 | 0 | 3.78458E-04 | -3.37157E-05 | 3.42643E-06 | -8.55046E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.1 | mm | 0.0564 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 46.1 | mm | 0.184 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
