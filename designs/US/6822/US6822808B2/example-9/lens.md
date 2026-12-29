# Zoom lens, 7 elements, 5.49 to 16.18 mm

- lens: US6822808B2/example-9
- source: US6822808B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.49 to 16.18
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 7 elements and 2 aspheric surfaces. The focal length is 5.49 to 16.18 mm. The table
gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.49 | not given | not given | 16.12 | 3.93 | 4.2 | 0.947612 |
| 2 | 10.6 | not given | not given | 5.84 | 11.43 | 3.82 | 0.941235 |
| 3 | 16.18 | not given | not given | 2.43 | 19.83 | 2.53 | 0.948788 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.343 | 1.4 | 1.80238 / 40.7 | element 1 |
| 2 | 4.841 | 1.87 | air | asphere |
| 3 | 9.75 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 49.125 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.564 | 2 | 1.7433 / 49.3 | element 3, asphere |
| 7 | 10.675 | 0.8 | 1.69895 / 30.1 | element 4 |
| 8 | 3.878 | 0.72 | air |  |
| 9 | 10.459 | 0.5 | 1.84666 / 23.9 | element 5 |
| 10 | 6.339 | 1.8 | 1.60311 / 60.6 | element 6 |
| 11 | -19.132 | d11 | air |  |
| 12 | 14.948 | 1.4 | 1.48749 / 70.2 | element 7 |
| 13 | -48.563 | d13 | air |  |
| 14 | infinity | 2.82 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.84876 | 1.105E-03 | -1.66493E-05 | 5.132E-07 | -2.00144E-08 | 3.39222E-10 |
| 6 | -0.126047 | -2.89482E-04 | -9.34418E-06 | 1.07843E-07 | -3.76119E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.49 | mm | 0.022 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 10.6 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 16.18 | mm | 0.0647 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
