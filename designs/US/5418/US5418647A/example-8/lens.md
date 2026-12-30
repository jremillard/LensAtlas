# Zoom lens, 5 elements, 39.03 to 59.01 mm, f/4.5 to 6.8

- lens: US5418647A/example-8
- source: US5418647A
- example: Example 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.03 to 59.01
- f_number: 4.5 to 6.8
- half_field_deg: 28.3 to 20
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens for use in a lens shutter
camera". It has 5 elements and 2 aspheric surfaces. The focal length is 39.03 to 59.01 mm at f/4.5
to 6.8, with a half field of 28.3 to 20 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 39.03 | 4.5 | 28.3 | 9.45 | 14.039083 |
| 2 | 47.87 | not given | not given | 6.15 | 23.294251 |
| 3 | 59.01 | 6.8 | 20 | 3.4 | 34.951985 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 2 | 1.583 / 30 | element 1, asphere |
| 2 | 21.121 | 6 | air |  |
| 3 | -789.94 | 0.7 | 1.78472 / 25.7 | element 2 |
| 4 | 30.188 | 2 | 1.58913 / 61.2 | element 3 |
| 5 | -12.974 | d5 | air |  |
| 6 | -35.699 | 3 | 1.583 / 30 | element 4 |
| 7 | -15.525 | 3.12 | air | asphere |
| 8 | -8.538 | 1.2 | 1.56883 / 56.3 | element 5 |
| 9 | -121.19 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.83474 | -1.1658E-04 | -6.7049E-07 | -1.6389E-08 | 9.0363E-11 |
| 7 | 0 | -9.383E-05 | -5.0183E-07 | -1.0759E-08 | -1.5165E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.03 | mm | 0.156 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 47.87 | mm | 0.191 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 59.01 | mm | 0.236 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is behind the first lens group. It does not say how far.
