# Zoom lens, 6 elements, 7.51 to 21.51 mm, f/3.84 to 6

- lens: US7646547B2/example-2
- source: US7646547B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.51 to 21.51
- f_number: 3.84 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens and image pickup
apparatus equipped with same". It has 6 elements and 5 aspheric surfaces. The focal length is 7.51
to 21.51 mm at f/3.84 to 6. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 7.51 | 3.84 | not given | 17.59 | 2.97 | 8.18 |
| 2 | 13.5 | 4.87 | not given | 7.75 | 5.98 | 12.89 |
| 3 | 21.51 | 6 | not given | 2.43 | 5.27 | 20.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.278 | 0.7 | 1.90366 / 31.32 | element 1, asphere |
| 2 | 11.423 | 2.19 | 1.94595 / 17.98 | element 2 |
| 3 | 101.992 | d3 | air | asphere |
| 4 | infinity | -0.4 | air |  |
| 5 | 4.853 | 2 | 1.8061 / 40.73 | element 3, asphere |
| 6 | 6.262 | 0.7 | 1.84666 / 23.78 | element 4 |
| 7 | 3.448 | 2 | 1.58313 / 59.38 | element 5 |
| 8 | 7.042 | 0.74 | air | asphere |
| 9 | infinity | d9 | air |  |
| 10 | 14 | 1.4 | 1.497 / 81.54 | element 6, asphere |
| 11 | -20.483 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.74415E-05 | 1.92625E-05 | -6.74734E-07 | 7.65589E-09 |
| 3 | 0 | 2.19531E-06 | 2.08307E-05 | -8.42305E-07 | 1.11273E-08 |
| 5 | -1.653 | 1.64937E-03 | 1.7773E-05 | -5.69688E-07 | 4.77908E-08 |
| 8 | 0.709 | 2.24931E-03 | 1.47533E-04 | -2.26007E-06 | 8.19389E-07 |
| 10 | 0 | 9.99841E-05 | 1.25435E-05 | -1.26758E-06 | 4.12786E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.51 | mm | 0.03 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.77 | mm | 0.0391 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.47 | mm | 0.0579 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 21.51 | mm | 0.086 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 21.92 | mm | 0.0877 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
