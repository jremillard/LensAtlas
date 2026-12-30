# Zoom lens, 4 elements, 4.38 to 8.45 mm, f/2.84 to 3.84

- lens: US7212242B2/example-9
- source: US7212242B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.38 to 8.45
- f_number: 2.84 to 3.84
- half_field_deg: 37.2 to 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 4
elements and 8 aspheric surfaces. The focal length is 4.38 to 8.45 mm at f/2.84 to 3.84, with a half
field of 37.2 to 21.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 4.38 | 2.84 | 37.2 | 6.59 | 2.77 |
| 2 | 6.08 | 3.28 | 28.6 | 3.46 | 4.13 |
| 3 | 8.45 | 3.84 | 21.4 | 1.42 | 5.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.039 | 1.2 | 1.883 / 40.76 | element 1, asphere |
| 2 | 4.217 | 1.62 | air | asphere |
| 3 | 5.885 | 1.27 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 9.267 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 3.053 | 3.93 | 1.497 / 81.54 | element 3, asphere |
| 7 | -6.282 | 0 | air | asphere |
| 8 | 6.618 | 0.8 | 1.84666 / 23.78 | element 4, asphere |
| 9 | 3.348 | d9 | air | asphere |
| 10 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.8 | air |  |
| 12 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.17076E-03 | -1.37514E-04 | 1.96035E-06 |
| 2 | 0 | 3.08247E-03 | 3.63679E-04 | -3.34382E-05 |
| 3 | 0 | -1.89408E-03 | 2.05447E-04 | -6.40061E-06 |
| 4 | 0 | -2.03988E-03 | 1.30917E-04 | -2.56924E-06 |
| 6 | 0 | -1.61253E-03 | -7.47302E-05 | -2.30842E-05 |
| 7 | 0 | 3.13913E-03 | -1.53242E-03 | 1.98597E-04 |
| 8 | 0 | -1.43433E-02 | -2.19219E-03 | 6.46815E-05 |
| 9 | 0 | -1.54578E-02 | -1.19883E-03 | 2.38275E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.38 | mm | 0.0175 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 8.45 | mm | 0.0338 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- **Doubtful: the focal length of position 2.** The patent prints 6.08. The table gives 6.184, and
  the printed F-number fits that too. It is not among the expected results.
