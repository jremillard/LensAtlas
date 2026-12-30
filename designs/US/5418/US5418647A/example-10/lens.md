# Zoom lens, 5 elements, 39 to 59.03 mm, f/5.4 to 8.2

- lens: US5418647A/example-10
- source: US5418647A
- example: Example 10, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 59.03
- f_number: 5.4 to 8.2
- half_field_deg: 28.25 to 19.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens for use in a lens shutter
camera". It has 5 elements and 2 aspheric surfaces. The focal length is 39 to 59.03 mm at f/5.4 to
8.2, with a half field of 28.25 to 19.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39 | 5.4 | 28.25 | 11.64 | 13.796913 |
| 2 | 47.73 | not given | not given | 7.43 | 23.869566 |
| 3 | 59.03 | 8.2 | 19.95 | 3.82 | 36.952863 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.141 | 1.5 | 1.583 / 30 | element 1 |
| 2 | 11.688 | 0.3 | air | asphere |
| 3 | 7.638 | 2 | 1.492 / 57 | element 2 |
| 4 | 20.494 | 4 | air | asphere |
| 5 | -39.636 | 3.45 | 1.79952 / 42.2 | element 3 |
| 6 | -14.418 | d6 | air |  |
| 7 | -72.663 | 3 | 1.492 / 57 | element 4 |
| 8 | -19.439 | 3.68 | air | asphere |
| 9 | -12.13 | 1.2 | 1.70154 / 41.2 | element 5 |
| 10 | -146.62 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.0509 | 1.5149E-05 | -1.3595E-07 | 0 |
| 4 | 12.18 | 2.8025E-04 | 0 | 0 |
| 8 | 0 | -3.2639E-05 | -2.512E-07 | -1.2684E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 47.73 | mm | 0.191 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 59.03 | mm | 0.236 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is behind the first lens group. It does not say how far.
