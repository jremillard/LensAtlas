# Zoom lens, 9 elements, 6.3 to 18.9 mm, f/2.5 to 5.3

- lens: US7248418B2/example-17
- source: US7248418B2
- example: Example 17, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 18.9
- f_number: 2.5 to 5.3
- half_field_deg: 29.3 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 9 elements and 4 aspheric surfaces. The focal length is 6.3 to 18.9 mm
at f/2.5 to 5.3, with a half field of 29.3 to 10.5 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.3 | 2.5 | 29.3 | 0.672 | 7.683 | 5.545 | 0.596 | 0.683636 |
| 2 | not given | not given | not given | 2.516 | 2.108 | 4.82 | 5.051 | 0.622848 |
| 3 | 18.9 | 5.3 | 10.5 | 0.408 | 0.2 | 4.479 | 9.409 | 0.516796 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.645 | 0.9 | 1.9229 / 18.9 | element 1 |
| 2 | 9.782 | 1.7 | air |  |
| 3 | infinity | 10.5 | 1.804 / 46.6 |  |
| 4 | infinity | 0.347 | air |  |
| 5 | -50.851 | 0.979 | 1.8467 / 23.8 | element 2 |
| 6 | -17.125 | d6 | air |  |
| 7 | -11.058 | 0.55 | 1.7015 / 41.2 | element 3 |
| 8 | 7.116 | 1.577 | 1.8467 / 23.8 | element 4 |
| 9 | 67.121 | d9 | air |  |
| 10 | 5.278 | 3.26 | 1.4875 / 70.2 | element 5 |
| 11 | -5.803 | 0.3 | 1.834 / 37.2 | element 6 |
| 12 | -89.923 | 0.2 | air | asphere |
| 13 | 6.225 | 2.332 | 1.4875 / 70.2 | element 7, asphere |
| 14 | -5.699 | 0.069 | air | asphere |
| 15 | 28.539 | 0.801 | 1.834 / 37.2 | element 8 |
| 16 | 8.006 | d16 | air | asphere |
| 17 | -5.316 | 0.5 | 1.8348 / 42.7 | element 9 |
| 18 | -24.116 | d18 | air |  |
| 19 | infinity | 0.6 | 1.5163 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 4.75E-04 | 1.1886E-05 | -2.2869E-06 | 2.3746E-07 |
| 13 | 0 | -1.0867E-03 | -5.828E-05 | -7.2467E-06 | 1.2741E-07 |
| 14 | 0 | 8.9802E-04 | -6.8994E-05 | 1.169E-06 | -1.7331E-07 |
| 16 | 0 | 1.033E-03 | 5.9134E-05 | 2.8816E-06 | -7.2933E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.051 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 18.9 | mm | 0.0756 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Stop: the text says that it is on the object side of the third lens unit and gives no distance.
- The focal length of position 2 is not printed.
