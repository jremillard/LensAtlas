# Zoom lens, 12 elements, 4.32 to 42.02 mm, f/1.65 to 2.88

- lens: US6606202B2/example-1
- source: US6606202B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.32 to 42.02
- f_number: 1.65 to 2.88
- half_field_deg: 24.3 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 12 elements and one aspheric surface. The focal length is 4.32 to 42.02 mm at
f/1.65 to 2.88, with a half field of 24.3 to 3.1 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.32 | 1.65 | 24.3 | 0.84 | 20.6 | 3.44 | 3.49 | 1.782887 |
| 2 | 5.33 | not given | not given | 3.67 | 17.76 | 2.91 | 4.02 | 1.784041 |
| 3 | 17.78 | not given | not given | 15.02 | 6.42 | 1.12 | 5.81 | 1.777477 |
| 4 | 42.02 | 2.88 | 3.1 | 19.75 | 1.69 | 4.12 | 2.81 | 1.776377 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.054 | 1.4 | 1.84666 / 23.9 | element 1 |
| 2 | 25.429 | 6.96 | 1.48749 / 70.2 | element 2 |
| 3 | -171.864 | 0.2 | air |  |
| 4 | 21.42 | 3.55 | 1.7725 / 49.6 | element 3 |
| 5 | 56.119 | d5 | air |  |
| 6 | 62.351 | 0.6 | 1.84666 / 23.9 | element 4 |
| 7 | 5.298 | 2.81 | air |  |
| 8 | -14.229 | 0.5 | 1.7859 / 44.2 | element 5 |
| 9 | 137.803 | 0.2 | air |  |
| 10 | 11.94 | 2.74 | 1.84666 / 23.9 | element 6 |
| 11 | -11.94 | 0.5 | 1.60311 / 60.6 | element 7 |
| 12 | 19.515 | d12 | air |  |
| 13 | infinity | 3.3 | air | stop |
| 14 | 12.798 | 1.89 | 1.8061 / 40.7 | element 8, asphere |
| 15 | 99.912 | 3.83 | air |  |
| 16 | 22.767 | 0.5 | 1.84666 / 23.9 | element 9 |
| 17 | 7.926 | 2.7 | 1.48749 / 70.2 | element 10 |
| 18 | -33.906 | 1.01 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 13.355 | 2.66 | 1.7859 / 44.2 | element 11 |
| 21 | -13.355 | 0.5 | 1.84666 / 23.9 | element 12 |
| 22 | 175.611 | d22 | air |  |
| 23 | infinity | 3.6 | 1.51633 / 64.1 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.70131 | -1.8642E-05 | -2.0047E-07 | 1.5637E-08 | -1.9706E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.32 | mm | 0.0173 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 5.33 | mm | 0.027 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.78 | mm | 0.089 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 42.02 | mm | 0.168 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
