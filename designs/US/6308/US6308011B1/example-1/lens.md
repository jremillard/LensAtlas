# Zoom lens, 7 elements, 5.29 to 15.47 mm, f/2.82

- lens: US6308011B1/example-1
- source: US6308011B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.29 to 15.47
- f_number: 2.82
- half_field_deg: 32.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographic apparatus having
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 5.29 to 15.47 mm at
f/2.82, with a half field of 32.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 5.29 | 2.82 | 32.15 | 14.69 | 4.15 | 3.781801 |
| 2 | 12.01 | not given | not given | 3.67 | 13.72 | 3.779706 |
| 3 | 15.47 | not given | not given | 1.73 | 18.65 | 3.77699 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.1 | 1.4 | 1.6935 / 53.2 | element 1 |
| 2 | 7.152 | 2.7 | air | asphere |
| 3 | 123.673 | 0.8 | 1.8061 / 40.9 | element 2 |
| 4 | 5.756 | 1.2 | air |  |
| 5 | 7.656 | 2.32 | 1.84666 / 23.8 | element 3 |
| 6 | 20.406 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 6.212 | 2.25 | 1.834 / 37.2 | element 4 |
| 9 | -96.25 | 0.19 | air |  |
| 10 | -22.222 | 1.9 | 1.84666 / 23.8 | element 5 |
| 11 | 6.352 | 1.1 | air |  |
| 12 | 8.942 | 2 | 1.6935 / 53.2 | element 6 |
| 13 | -35.122 | d13 | air | asphere |
| 14 | 11.508 | 1.3 | 1.48749 / 70.2 | element 7 |
| 15 | 78.476 | 0.65 | air |  |
| 16 | infinity | 3.44 | 1.51633 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.403496 | -8.5261E-05 | -2.58782E-06 | -3.95466E-08 | -2.09606E-09 |
| 13 | -102.695 | 3.9293E-04 | 2.17609E-05 | 1.74621E-06 | -9.34319E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.29 | mm | 0.0212 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 15.47 | mm | 0.0619 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the patent prints one F-number, 1:2.82, for the whole zoom range. At the middle and the
  long end no light would get through the edge of such a wide beam, so the number is taken for the
  short end only.
