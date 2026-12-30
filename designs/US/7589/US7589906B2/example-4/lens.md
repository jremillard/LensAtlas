# Zoom lens, 7 elements, 8.04 to 22.8 mm, f/2.88 to 5.09

- lens: US7589906B2/example-4
- source: US7589906B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.04 to 22.8
- f_number: 2.88 to 5.09
- half_field_deg: 28.6 to 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and an image pickup
apparatus including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 8.04
to 22.8 mm at f/2.88 to 5.09, with a half field of 28.6 to 10.6 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.04 | 2.88 | 28.6 | 17.44 | 0.62 | 5.68 | 1.85 | 1.518021 |
| 2 | 19.4 | not given | not given | 3.04 | 0.36 | 6.1 | 8.1 | 1.470795 |
| 3 | 22.8 | 5.09 | 10.6 | 1.49 | 0.29 | 6.23 | 9.84 | 1.482013 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.708 | 1.6 | 1.882997 / 40.8 | element 1 |
| 2 | 6.061 | 1.45 | air | asphere |
| 3 | 9.198 | 2 | 1.805181 / 25.4 | element 2 |
| 4 | 30.26 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 10.872 | 1.82 | 1.80238 / 40.6 | element 3, asphere |
| 7 | -36.014 | 1.51 | 1.84666 / 23.9 | element 4 |
| 8 | 13.203 | d8 | air |  |
| 9 | 8.162 | 2.35 | 1.48749 / 70.2 | element 5 |
| 10 | -9.376 | d10 | air |  |
| 11 | -6.601 | 2 | 1.68378 / 31.1 | element 6 |
| 12 | -3.983 | 0.9 | 1.882997 / 40.8 | element 7 |
| 13 | -13.094 | d13 | air |  |
| 14 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.54963 | 1.21177E-03 | -1.9542E-05 | 4.86533E-07 | -5.63819E-09 |
| 6 | -2.3255 | -9.91472E-05 | -4.7838E-06 | -4.19265E-07 | 1.01218E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.04 | mm | 0.0322 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 19.4 | mm | 0.0776 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 22.8 | mm | 0.0912 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The other examples have a third aspheric surface behind d10. The patent prints none for this
  example, and real rays at the edge of the field spread by 0.15 mm with the printed table.
