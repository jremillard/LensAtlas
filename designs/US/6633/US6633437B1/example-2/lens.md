# Zoom lens, 8 elements, 5.1 to 14.86 mm, f/2.86 to 3.6

- lens: US6633437B1/example-2
- source: US6633437B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.1 to 14.86
- f_number: 2.86 to 3.6
- half_field_deg: 32.7 to 12.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
it". It has 8 elements and 2 aspheric surfaces. The focal length is 5.1 to 14.86 mm at f/2.86 to
3.6, with a half field of 32.7 to 12.45 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.86 | 32.7 | 0.6 | 16.57 | 4.32 | 2.19 | 1.606781 |
| 2 | 6.35 | not given | not given | 2.5 | 12.33 | 4.64 | 2.74 | 1.604685 |
| 3 | 8.7 | not given | not given | 5.2 | 7.19 | 5.15 | 3.75 | 1.601137 |
| 4 | 14.03 | not given | not given | 9.94 | 2.09 | 7.89 | 5.11 | 1.609182 |
| 5 | 14.86 | 3.6 | 12.45 | 10.8 | 1.98 | 8.92 | 4.99 | 1.604738 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.229 | 3.2 | 1.51633 / 64.1 | element 1 |
| 2 | 209.706 | d2 | air |  |
| 3 | 22.982 | 0.8 | 1.83481 / 42.7 | element 2 |
| 4 | 7.148 | 3.26 | air |  |
| 5 | 424.55 | 0.6 | 1.7725 / 49.6 | element 3 |
| 6 | 10.708 | 1.2 | air |  |
| 7 | 10.706 | 1.9 | 1.84666 / 23.9 | element 4 |
| 8 | 26.443 | d8 | air |  |
| 9 | infinity | 2.5 | air | stop |
| 10 | 6.681 | 1.8 | 1.8061 / 40.7 | element 5, asphere |
| 11 | -330.515 | 0.2 | air |  |
| 12 | 7.031 | 1.5 | 1.6968 / 55.5 | element 6 |
| 13 | 260.771 | 0.5 | 1.84666 / 23.9 | element 7 |
| 14 | 3.927 | d14 | air |  |
| 15 | 13.394 | 1.9 | 1.7433 / 49.3 | element 8, asphere |
| 16 | -44.584 | d16 | air |  |
| 17 | infinity | 3.12 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -2.4528 | 7.1613E-04 | -6.4707E-06 | -1.4291E-07 |
| 15 | 2.8006 | -1.5527E-04 | -3.4558E-06 | 2.2626E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 6.35 | mm | 0.0254 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 8.7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 14.03 | mm | 0.0561 | printed | lens table of Example 2 in text.md |
| f_5 | focal length | position 5 | 14.86 | mm | 0.0594 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
