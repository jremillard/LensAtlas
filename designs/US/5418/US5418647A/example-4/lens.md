# Zoom lens, 5 elements, 39.03 to 59.09 mm, f/5.4 to 8.2

- lens: US5418647A/example-4
- source: US5418647A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.03 to 59.09
- f_number: 5.4 to 8.2
- half_field_deg: 29 to 20.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens for use in a lens shutter
camera". It has 5 elements and 3 aspheric surfaces. The focal length is 39.03 to 59.09 mm at f/5.4
to 8.2, with a half field of 29 to 20.35 degrees. The table gives 3 positions.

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
| 1 | 39.03 | 5.4 | 29 | 10.14 | 18.217416 |
| 2 | 48.1 | not given | not given | 7.11 | 28.709092 |
| 3 | 59.09 | 8.2 | 20.35 | 4.68 | 41.431929 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.025 | 1.5 | 1.583 / 30 | element 1, asphere |
| 2 | 17.144 | 2 | air |  |
| 3 | -15.926 | 1.5 | 1.583 / 30 | element 2 |
| 4 | -18.135 | 3 | air | asphere |
| 5 | 36.605 | 3 | 1.48749 / 70.2 | element 3 |
| 6 | -11.519 | d6 | air |  |
| 7 | -25.392 | 2.8 | 1.492 / 57 | element 4 |
| 8 | -12.584 | 3.15 | air | asphere |
| 9 | -9.518 | 1.2 | 1.65844 / 50.9 | element 5 |
| 10 | -73.752 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 3.0871 | -1.6594E-04 | -4.0124E-07 | 0 |
| 4 | 0 | 2.1702E-05 | 2.111E-06 | 0 |
| 8 | 0 | -3.2581E-05 | -9.4637E-08 | -6.7484E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.03 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 48.1 | mm | 0.192 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 59.09 | mm | 0.236 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is behind the first lens group. It does not say how far.
