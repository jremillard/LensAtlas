# Zoom lens, 8 elements, 6.88 to 46.28 mm, f/3.3 to 5.67

- lens: US7433132B2/example-1
- source: US7433132B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.88 to 46.28
- f_number: 3.3 to 5.67
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.88 to
46.28 mm at f/3.3 to 5.67. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.88 | 3.3 | not given | 0.71 | 12.31 | 2.3 | 5.06 |
| 2 | 16.85 | 4.43 | not given | 7.57 | 6.87 | 8.77 | 3.68 |
| 3 | 46.28 | 5.67 | not given | 13.7 | 0.6 | 15.01 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.698 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 17.688 | 4.06 | 1.497 / 81.54 | element 2 |
| 3 | -29.133 | d3 | air | asphere |
| 4 | -12.208 | 0.9 | 1.8061 / 40.88 | element 3, asphere |
| 5 | 5.778 | 0.98 | air | asphere |
| 6 | 9.168 | 1.9 | 1.92286 / 18.9 | element 4 |
| 7 | 26.277 | d7 | air |  |
| 8 | infinity | 0.98 | air |  |
| 9 | infinity | -0.1 | air |  |
| 10 | 4.6 | 3.01 | 1.497 / 81.54 | element 5, asphere |
| 11 | -11.717 | 0.2 | air | asphere |
| 12 | 4.992 | 1.26 | 1.60342 / 38.03 | element 6 |
| 13 | 8.287 | 0.39 | 2.0033 / 28.27 | element 7 |
| 14 | 3.23 | 0.7 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 24.719 | 1.93 | 1.7433 / 49.33 | element 8, asphere |
| 17 | -69.248 | d17 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.82038E-05 | -8.4809E-08 | 3.61465E-10 | -2E-08 |
| 4 | 0.089 | 4.60626E-05 | 1.28261E-05 | -1.58317E-07 | -2E-08 |
| 5 | -0.406 | -5.63186E-04 | 8.35981E-06 | 2.80302E-07 | -2E-08 |
| 10 | -0.227 | -1.01015E-03 | -2.49056E-05 | 1.98114E-06 | -2E-08 |
| 11 | 0 | 6.0477E-04 | -2.94658E-05 | 1.98114E-06 | -2E-08 |
| 16 | 0 | 1.18442E-04 | 3.01521E-06 | 4.62981E-07 | -2E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.88 | mm | 0.0275 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 16.85 | mm | 0.0674 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 46.28 | mm | 0.185 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
