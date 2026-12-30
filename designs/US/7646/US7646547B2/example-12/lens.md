# Zoom lens, 6 elements, 7.51 to 21.62 mm, f/3.53 to 6

- lens: US7646547B2/example-12
- source: US7646547B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.51 to 21.62
- f_number: 3.53 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens and image pickup
apparatus equipped with same". It has 6 elements and 7 aspheric surfaces. The focal length is 7.51
to 21.62 mm at f/3.53 to 6. The table gives 3 positions.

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
| 1 | 7.51 | 3.53 | not given | 15.14 | 3.07 | 3 |
| 2 | 13.51 | 4.6 | not given | 5.98 | 4.3 | 5.35 |
| 3 | 21.62 | 6 | not given | 1.49 | 4 | 10.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.713 | 0.7 | 1.90366 / 31.32 | element 1, asphere |
| 2 | 18.969 | 1.54 | 1.63494 / 23.22 | element 2, asphere |
| 3 | 100 | d3 | air | asphere |
| 4 | infinity | -0.4 | air |  |
| 5 | 4.385 | 2.18 | 1.8061 / 40.73 | element 3, asphere |
| 6 | 5.648 | 0.73 | 1.84666 / 23.78 | element 4 |
| 7 | 3.45 | 2.13 | 1.58313 / 59.38 | element 5 |
| 8 | 8.777 | 0.64 | air | asphere |
| 9 | infinity | d9 | air |  |
| 10 | 9.572 | 1.4 | 1.497 / 81.54 | element 6, asphere |
| 11 | 12.809 | d11 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.22078E-04 | 8.37534E-06 | -8.16149E-07 | 1.31562E-08 |
| 2 | 1.014 | 2.39436E-03 | 4.09562E-05 | -2.46113E-06 | -1.60636E-08 |
| 3 | 0 | -7.89414E-04 | 2.0641E-05 | -1.32623E-06 | 3.81678E-08 |
| 5 | -1.43 | 1.8063E-03 | 4.88714E-05 | -1.54594E-06 | 1.1146E-07 |
| 8 | 6.388 | 3.9446E-03 | 5.66061E-04 | -4.60055E-05 | 1.75053E-05 |
| 10 | 0 | -9.15114E-06 | 6.05375E-05 | 1.79123E-05 | -4.84755E-07 |
| 11 | 0 | -6.32528E-04 | -9.76173E-06 | 1.82808E-05 | 2.04038E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.51 | mm | 0.03 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.57 | mm | 0.0183 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 13.51 | mm | 0.054 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.91 | mm | 0.0276 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 21.62 | mm | 0.0865 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.71 | mm | 0.0468 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
