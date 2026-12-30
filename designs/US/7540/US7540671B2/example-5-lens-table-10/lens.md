# Zoom lens, 7 elements, 4.7 to 13 mm, f/2.8 to 5

- lens: US7540671B2/example-5-lens-table-10
- source: US7540671B2
- example: Example 5 lens table 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 13
- f_number: 2.8 to 5
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 7 elements and 7 aspheric surfaces. The focal length is 4.7 to 13 mm at
f/2.8 to 5, with a half field of 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 2.8 | 3 | 6.04 | 1.34 | 1.76 | 0.689365 |
| 2 | 7.6 | 3.8 | not given | 3.32 | 1.32 | 4.49 | 0.683762 |
| 3 | 13 | 5 | not given | 0.55 | 2.66 | 5.93 | 0.667771 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.395 | 0.6 | 1.6779 / 55.34 | element 1, asphere |
| 2 | 4.439 | 0.98 | 1.68893 / 31.07 | element 2 |
| 3 | 21.458 | d3 | air | asphere |
| 4 | infinity | 0.08 | air | stop |
| 5 | 13.194 | 0.65 | 1.497 / 81.54 | element 3, asphere |
| 6 | -10.912 | 0.19 | air |  |
| 7 | 2.999 | 1.34 | 1.7432 / 49.34 | element 4, asphere |
| 8 | -5.935 | 0.6 | 1.68893 / 31.07 | element 5 |
| 9 | 3.541 | d9 | air | asphere |
| 10 | -54.527 | 0.6 | 1.68893 / 31.07 | element 6 |
| 11 | 6.26 | d11 | air | asphere |
| 12 | 30.988 | 1.48 | 1.68893 / 31.07 | element 7 |
| 13 | -5.446 | 1 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.576 | -6.63222E-04 | 5.19142E-05 | 3.41858E-06 |
| 3 | -31.443 | -4.24448E-04 | -2.32455E-07 | 1.82275E-05 |
| 5 | 32.85 | -2.19377E-03 | -7.72833E-05 | 7.53132E-06 |
| 7 | -1.055 | 7.33888E-03 | 4.41996E-04 | -1.81717E-05 |
| 9 | -10.179 | 4.50999E-02 | -4.61578E-03 | 1.84744E-03 |
| 11 | -24.461 | 1.24411E-02 | -2.06313E-03 | 1.94143E-04 |
| 13 | -11.947 | -4.12632E-03 | 2.43311E-04 | -7.32948E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 5 lens table 10 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.051 | printed | lens table of Example 5 lens table 10 in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | lens table of Example 5 lens table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
