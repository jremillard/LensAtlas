# Zoom lens, 5 elements, 5.5 to 10.96 mm, f/2.8 to 5.6

- lens: US7540671B2/example-2-lens-table-4
- source: US7540671B2
- example: Example 2 lens table 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 10.96
- f_number: 2.8 to 5.6
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 5 elements and 4 aspheric surfaces. The focal length is 5.5 to 10.96 mm
at f/2.8 to 5.6, with a half field of 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.8 | 3 | 1.82 | 0.39 | 0.710991 |
| 2 | 7.78 | 4 | not given | 0.81 | 2.92 | 0.723939 |
| 3 | 10.96 | 5.6 | not given | 0.1 | 6.55 | 0.639102 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.61 | air | stop |
| 2 | -2.48 | 0.6 | 1.497 / 81.54 | element 1, asphere |
| 3 | -2.82 | 0.63 | air | asphere |
| 4 | 8.606 | 0.6 | 1.68893 / 31.07 | element 2 |
| 5 | 2.625 | 1.24 | 1.58913 / 61.14 | element 3 |
| 6 | -2.953 | d6 | air | asphere |
| 7 | -7.436 | 0.63 | 1.84666 / 23.78 | element 4 |
| 8 | -4.115 | 0.73 | air |  |
| 9 | -2.736 | 0.6 | 1.8061 / 40.92 | element 5, asphere |
| 10 | 26.678 | d10 | air |  |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.1889E-03 | 6.43068E-03 | 2.08572E-03 | 0 |
| 3 | -1.389 | -3.33499E-04 | 5.27759E-03 | 2.05797E-03 | 0 |
| 6 | -0.816 | -2.04253E-03 | -1.18792E-03 | 3.09456E-04 | -7.24211E-05 |
| 9 | -3.385 | -1.65664E-02 | 1.45807E-03 | -8.20014E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 2 lens table 4 in text.md |
| f_2 | focal length | position 2 | 7.78 | mm | 0.0311 | printed | lens table of Example 2 lens table 4 in text.md |
| f_3 | focal length | position 3 | 10.96 | mm | 0.0438 | printed | lens table of Example 2 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
