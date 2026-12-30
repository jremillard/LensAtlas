# Zoom lens, 5 elements, 39.02 to 58.99 mm, f/4.5 to 6.8

- lens: US5418647A/example-9
- source: US5418647A
- example: Example 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.02 to 58.99
- f_number: 4.5 to 6.8
- half_field_deg: 28.3 to 20.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens for use in a lens shutter
camera". It has 5 elements and 2 aspheric surfaces. The focal length is 39.02 to 58.99 mm at f/4.5
to 6.8, with a half field of 28.3 to 20.05 degrees. The table gives 3 positions.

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
| 1 | 39.02 | 4.5 | 28.3 | 9.24 | 14.073903 |
| 2 | 47.95 | not given | not given | 5.89 | 23.67835 |
| 3 | 58.99 | 6.8 | 20.05 | 3.14 | 35.598994 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 2 | 1.492 / 57 | element 1, asphere |
| 2 | 21.591 | 5.8 | air |  |
| 3 | -174.63 | 2.5 | 1.58913 / 61.2 | element 2 |
| 4 | -8.989 | 0.7 | 1.78472 / 25.7 | element 3 |
| 5 | -12.465 | d5 | air |  |
| 6 | -23.545 | 3 | 1.583 / 30 | element 4 |
| 7 | -14.443 | 3.78 | air | asphere |
| 8 | -8.722 | 1.2 | 1.56883 / 56.3 | element 5 |
| 9 | -57.066 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.9012 | -1.6901E-04 | -1.0774E-06 | -1.6737E-08 | 8.0349E-12 |
| 7 | 0 | -7.1096E-05 | -1.0109E-07 | -2.0585E-08 | 1.7804E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.02 | mm | 0.156 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 47.95 | mm | 0.192 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 58.99 | mm | 0.236 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is behind the first lens group. It does not say how far.
