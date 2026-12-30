# Zoom lens, 7 elements, 7.51 to 21.62 mm, f/3.83 to 6

- lens: US7646547B2/example-5
- source: US7646547B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.51 to 21.62
- f_number: 3.83 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens and image pickup
apparatus equipped with same". It has 7 elements and 6 aspheric surfaces. The focal length is 7.51
to 21.62 mm at f/3.83 to 6. The table gives 3 positions.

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
| 1 | 7.51 | 3.83 | not given | 18.05 | 3.07 | 7.12 |
| 2 | 13.5 | 4.87 | not given | 8.08 | 5.81 | 11.34 |
| 3 | 21.62 | 6 | not given | 2.53 | 5.1 | 18.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.496 | 0.7 | 1.90366 / 31.32 | element 1, asphere |
| 2 | 11.651 | 1.6 | 1.94595 / 17.98 | element 2, asphere |
| 3 | 120.518 | d3 | air | asphere |
| 4 | infinity | -0.4 | air |  |
| 5 | 5.011 | 2 | 1.8061 / 40.73 | element 3, asphere |
| 6 | 9.861 | 0.9 | 1.84666 / 23.78 | element 4 |
| 7 | 3.994 | 2 | 1.58313 / 59.38 | element 5 |
| 8 | 7.362 | 0.64 | air | asphere |
| 9 | infinity | d9 | air |  |
| 10 | 14 | 1.4 | 1.497 / 81.54 | element 6, asphere |
| 11 | -25.543 | 1 | 1.94595 / 17.98 | element 7 |
| 12 | -24.847 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.38894E-05 | 2.14564E-05 | -7.37668E-07 | 8.0174E-09 |
| 2 | 1.549 | 3.21241E-04 | -2.09401E-05 | 4.65732E-07 | -1.99254E-09 |
| 3 | 0 | 3.14284E-05 | 2.28984E-05 | -8.8593E-07 | 1.09228E-08 |
| 5 | -1.745 | 1.62305E-03 | 1.37282E-05 | -4.14769E-07 | 3.67154E-08 |
| 8 | 1.277 | 2.481E-03 | 1.74672E-04 | -3.77235E-06 | 1.25351E-06 |
| 10 | 0 | 1.59776E-04 | 1.39303E-05 | -1.32488E-06 | 4.37187E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.51 | mm | 0.03 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.7 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.92 | mm | 0.0517 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 21.62 | mm | 0.0865 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 20.17 | mm | 0.0807 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
