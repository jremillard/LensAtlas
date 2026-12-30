# Zoom lens, 6 elements, 39.01 to 58.98 mm, f/5.4 to 8.2

- lens: US5418647A/example-3
- source: US5418647A
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.01 to 58.98
- f_number: 5.4 to 8.2
- half_field_deg: 28.45 to 20
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens for use in a lens shutter
camera". It has 6 elements and 3 aspheric surfaces. The focal length is 39.01 to 58.98 mm at f/5.4
to 8.2, with a half field of 28.45 to 20 degrees. The table gives 3 positions.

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
| 1 | 39.01 | 5.4 | 28.45 | 9.31 | 14.722524 |
| 2 | 48.07 | not given | not given | 6.7 | 23.47871 |
| 3 | 58.98 | 8.2 | 20 | 4.63 | 33.970491 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 1.5 | 1.583 / 30 | element 1, asphere |
| 2 | 18 | 1.8 | air |  |
| 3 | -18 | 1.5 | 1.583 / 30 | element 2 |
| 4 | -20 | 3 | air | asphere |
| 5 | 125.94 | 0.8 | 1.6727 / 32.1 | element 3 |
| 6 | 22.226 | 3 | 1.51633 / 64.1 | element 4 |
| 7 | -10.993 | d7 | air |  |
| 8 | -28.401 | 2.8 | 1.583 / 30 | element 5 |
| 9 | -15.595 | 3.83 | air | asphere |
| 10 | -8.866 | 1.2 | 1.65844 / 50.9 | element 6 |
| 11 | -67.663 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -8.5E-05 | -9.5E-07 | 0 |
| 4 | 0 | 8.5E-05 | 9.5E-07 | 0 |
| 9 | 0 | -8.1359E-05 | -6.2893E-07 | -1.1203E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.01 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 48.07 | mm | 0.192 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 58.98 | mm | 0.236 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is behind the first lens group. It does not say how far.
