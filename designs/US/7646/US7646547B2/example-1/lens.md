# Zoom lens, 7 elements, 7.51 to 21.62 mm, f/3.8 to 6

- lens: US7646547B2/example-1
- source: US7646547B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.51 to 21.62
- f_number: 3.8 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens and image pickup
apparatus equipped with same". It has 7 elements and 6 aspheric surfaces. The focal length is 7.51
to 21.62 mm at f/3.8 to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 |
|---|---|---|---|---|---|---|
| 1 | 7.51 | 3.8 | not given | 17.3 | 2.97 | 7.69 |
| 2 | 13.5 | 4.82 | not given | 7.83 | 4.98 | 12.51 |
| 3 | 21.62 | 6 | not given | 2.77 | 4.93 | 20.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.266 | 0.7 | 1.90366 / 31.32 | element 1, asphere |
| 2 | 10.64 | 1.43 | 1.94595 / 17.98 | element 2, asphere |
| 3 | 120.518 | d3 | air | asphere |
| 4 | infinity | -0.4 | air |  |
| 5 | 5.323 | 2.15 | 1.8061 / 40.73 | element 3, asphere |
| 6 | 11.829 | 1.09 | 1.84666 / 23.78 | element 4 |
| 7 | 4.228 | 2 | 1.58313 / 59.38 | element 5 |
| 8 | 8.8 | 0.74 | air | asphere |
| 9 | infinity | d9 | air |  |
| 10 | 31.396 | 1.4 | 1.618 / 63.33 | element 6, asphere |
| 11 | -16.128 | 1 | 1.94595 / 17.98 | element 7 |
| 12 | -17.23 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.25854E-04 | 1.86696E-05 | -7.96203E-07 | 1.00881E-08 |
| 2 | 0.896 | 5.34315E-04 | -6.014E-05 | 3.0615E-06 | -5.43479E-08 |
| 3 | 0 | 1.40815E-04 | 1.94199E-05 | -8.79011E-07 | 1.17235E-08 |
| 5 | -1.905 | 1.5079E-03 | 3.42444E-06 | 4.39108E-07 | -1.94935E-08 |
| 8 | 1.307 | 2.56621E-03 | 8.98679E-05 | 1.50168E-05 | -9.32075E-07 |
| 10 | 0 | 2.34287E-04 | 4.67565E-06 | -1.46515E-07 | -2.23974E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.51 | mm | 0.03 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.27 | mm | 0.0371 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.09 | mm | 0.0564 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 21.62 | mm | 0.0865 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 21.84 | mm | 0.0874 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
