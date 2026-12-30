# Zoom lens, 6 elements, 38.99 to 58.96 mm, f/5.4 to 8.2

- lens: US5418647A/example-1
- source: US5418647A
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.99 to 58.96
- f_number: 5.4 to 8.2
- half_field_deg: 28.3 to 20
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens for use in a lens shutter
camera". It has 6 elements and 2 aspheric surfaces. The focal length is 38.99 to 58.96 mm at f/5.4
to 8.2, with a half field of 28.3 to 20 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 38.99 | 5.4 | 28.3 | 10.05 | 13.932852 |
| 2 | 47.73 | not given | not given | 7.24 | 22.401555 |
| 3 | 58.96 | 8.2 | 20 | 4.85 | 33.293311 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.789 | 1.5 | 1.583 / 30 | element 1, asphere |
| 2 | 20.031 | 2 | air |  |
| 3 | -16.145 | 1.5 | 1.583 / 30 | element 2 |
| 4 | -17.114 | 3 | air |  |
| 5 | 59.172 | 0.8 | 1.6727 / 32.1 | element 3 |
| 6 | 18.958 | 3 | 1.51633 / 64.1 | element 4 |
| 7 | -12.834 | d7 | air |  |
| 8 | -36.946 | 2.8 | 1.583 / 30 | element 5 |
| 9 | -18.068 | 4.15 | air | asphere |
| 10 | -9.556 | 1.2 | 1.65844 / 50.9 | element 6 |
| 11 | -93.747 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.96015 | -1.2086E-04 | -1.5357E-06 | 0 |
| 9 | 0 | -5.9803E-05 | -4.7589E-07 | -6.0761E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.99 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 47.73 | mm | 0.191 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 58.96 | mm | 0.236 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is behind the first lens group. It does not say how far.
