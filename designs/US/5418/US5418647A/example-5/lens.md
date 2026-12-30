# Zoom lens, 4 elements, 39.08 to 58.88 mm, f/5.4 to 8.2

- lens: US5418647A/example-5
- source: US5418647A
- example: Example 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.08 to 58.88
- f_number: 5.4 to 8.2
- half_field_deg: 28.35 to 20.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens for use in a lens shutter
camera". It has 4 elements and 3 aspheric surfaces. The focal length is 39.08 to 58.88 mm at f/5.4
to 8.2, with a half field of 28.35 to 20.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 39.08 | 5.4 | 28.35 | 23.49 | 10.652801 |
| 2 | 49.02 | not given | not given | 18.46 | 22.287276 |
| 3 | 58.88 | 8.2 | 20.05 | 15.15 | 33.818762 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.085 | 1.5 | 1.583 / 30 | element 1, asphere |
| 2 | 27.686 | 2 | air |  |
| 3 | -15.695 | 1.5 | 1.583 / 30 | element 2 |
| 4 | -21.513 | 3 | air | asphere |
| 5 | 49.394 | 3 | 1.48749 / 70.2 | element 3 |
| 6 | -12.98 | d6 | air |  |
| 7 | -15.737 | 2 | 1.492 / 57 | element 4, asphere |
| 8 | -322.23 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 4.9595 | -1.0402E-04 | -5.8816E-07 | 0 |
| 4 | -7.1268 | -8.7871E-05 | 1.2684E-06 | 0 |
| 7 | 0 | -1.7132E-05 | -5.2534E-08 | 5.1979E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.08 | mm | 0.156 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 49.02 | mm | 0.196 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 58.88 | mm | 0.236 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is behind the first lens group. It does not say how far.
