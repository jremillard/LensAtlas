# Zoom lens, 6 elements, 39.02 to 69.05 mm, f/5.4 to 9.5

- lens: US5418647A/example-2
- source: US5418647A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.02 to 69.05
- f_number: 5.4 to 9.5
- half_field_deg: 28.35 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens for use in a lens shutter
camera". It has 6 elements and 3 aspheric surfaces. The focal length is 39.02 to 69.05 mm at f/5.4
to 9.5, with a half field of 28.35 to 17.4 degrees. The table gives 3 positions.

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
| 1 | 39.02 | 5.4 | 28.35 | 11.45 | 12.954015 |
| 2 | 53.02 | not given | not given | 6.93 | 27.089956 |
| 3 | 69.05 | 9.5 | 17.4 | 4.01 | 43.260409 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.727 | 1.5 | 1.583 / 30 | element 1, asphere |
| 2 | 25.259 | 2 | air |  |
| 3 | -13 | 1.5 | 1.492 / 57 | element 2, asphere |
| 4 | -14.808 | 3 | air |  |
| 5 | 37.908 | 0.8 | 1.62004 / 36.3 | element 3 |
| 6 | 15.625 | 3 | 1.51633 / 64.1 | element 4 |
| 7 | -14.475 | d7 | air |  |
| 8 | -38.402 | 3.8 | 1.583 / 30 | element 5, asphere |
| 9 | -22.163 | 4.58 | air |  |
| 10 | -10.46 | 1.2 | 1.65844 / 50.9 | element 6 |
| 11 | -60.305 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.53539 | -1.0701E-04 | -4.9724E-07 | 0 |
| 3 | 0.89031 | 7.1121E-05 | -1.1869E-07 | 0 |
| 8 | 0 | 5.0685E-05 | 1.5302E-07 | 3.4529E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.02 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 53.02 | mm | 0.212 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 69.05 | mm | 0.276 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is behind the first lens group. It does not say how far.
