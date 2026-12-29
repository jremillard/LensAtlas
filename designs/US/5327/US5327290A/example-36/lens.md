# Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8

- lens: US5327290A/example-36
- source: US5327290A
- example: Example 36, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 4 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | not given | 12.461 | 10.447536 |
| 2 | 58.5 | 5.4 | not given | 7.385 | 27.315059 |
| 3 | 86.6 | 8 | not given | 4 | 52.077633 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.992 | 2.943 | 1.84666 / 23.82 | element 1, asphere |
| 2 | 15.542 | 4.284 | air | asphere |
| 3 | 53.885 | 5.221 | 1.5168 / 64.2 | element 2 |
| 4 | -12.305 | d4 | air |  |
| 5 | -34.385 | 2.4 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -28.763 | 5.8 | air | asphere |
| 7 | -10.364 | 1.044 | 1.7425 / 52.47 | element 4 |
| 8 | -31.13 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.1243 | -1.3352E-04 | -2.2319E-07 | -1.8564E-08 | 2.7791E-10 | -2.9732E-12 |
| 2 | 0.5798 | -9.7176E-05 | -1.8961E-07 | 2.099E-09 | -5.8572E-11 | -5.0061E-13 |
| 5 | -0.05459 | 7.0385E-05 | 1.7433E-07 | 1.3345E-08 | -2.7731E-10 | 1.8257E-12 |
| 6 | -0.00434 | 8.7637E-06 | 2.7499E-07 | -3.2285E-09 | 2.3672E-13 | -1.3116E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 36 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | lens table of Example 36 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | lens table of Example 36 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
