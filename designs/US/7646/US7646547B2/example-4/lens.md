# Zoom lens, 7 elements, 7.51 to 21.62 mm, f/3.82 to 6

- lens: US7646547B2/example-4
- source: US7646547B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.51 to 21.62
- f_number: 3.82 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens and image pickup
apparatus equipped with same". It has 7 elements and 5 aspheric surfaces. The focal length is 7.51
to 21.62 mm at f/3.82 to 6. The table gives 3 positions.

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
| 1 | 7.51 | 3.82 | not given | 17.12 | 2.97 | 7.11 |
| 2 | 13.44 | 4.88 | not given | 7.62 | 6.19 | 11.35 |
| 3 | 21.62 | 6 | not given | 2.09 | 5.25 | 19.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.017 | 0.7 | 1.90366 / 31.32 | element 1, asphere |
| 2 | 11.214 | 2.45 | 1.94595 / 17.98 | element 2 |
| 3 | 120.518 | d3 | air | asphere |
| 4 | infinity | -0.4 | air |  |
| 5 | 4.995 | 2.09 | 1.8061 / 40.73 | element 3, asphere |
| 6 | 9.18 | 0.91 | 1.84666 / 23.78 | element 4 |
| 7 | 3.878 | 2 | 1.58313 / 59.38 | element 5 |
| 8 | 7.393 | 0.74 | air | asphere |
| 9 | infinity | d9 | air |  |
| 10 | 14 | 1.4 | 1.497 / 81.54 | element 6, asphere |
| 11 | -24.036 | 1 | 1.94595 / 17.98 | element 7 |
| 12 | -23.33 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.93898E-05 | 2.0205E-05 | -7.16655E-07 | 8.24537E-09 |
| 3 | 0 | -5.40678E-06 | 2.18912E-05 | -9.29715E-07 | 1.29057E-08 |
| 5 | -1.753 | 1.61802E-03 | 1.30324E-05 | -5.37442E-07 | 4.61596E-08 |
| 8 | 1.235 | 2.46506E-03 | 1.7441E-04 | -6.80292E-06 | 1.62237E-06 |
| 10 | 0 | 1.52134E-04 | 1.19379E-05 | -1.21368E-06 | 4.06969E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.51 | mm | 0.03 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.69 | mm | 0.0348 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13.44 | mm | 0.0538 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.93 | mm | 0.0517 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 21.62 | mm | 0.0865 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 20.6 | mm | 0.0824 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
