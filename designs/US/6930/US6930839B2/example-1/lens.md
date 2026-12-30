# Zoom lens, 6 elements, 6 to 17.3 mm, f/2.95 to 4.58

- lens: US6930839B2/example-1
- source: US6930839B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.3
- f_number: 2.95 to 4.58
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens device". It has 6 elements and 5
aspheric surfaces. The focal length is 6 to 17.3 mm at f/2.95 to 4.58. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 6 | 2.95 | not given | 21.597 | 1 | 1.001323 |
| 2 | 13.8 | 4.08 | not given | 5.154 | 10.165 | 1.001213 |
| 3 | 17.3 | 4.58 | not given | 2.607 | 14.254 | 1.000524 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24 | 1.2 | 1.5251 / 56.38 | element 1, asphere |
| 2 | 8.537 | d2 | air | asphere |
| 3 | 8.946 | 2.62 | 1.7545 / 51.57 | element 2 |
| 4 | -28.455 | 1.88 | air |  |
| 5 | -14.577 | 0.8 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 155.719 | 0.8 | air | asphere |
| 7 | infinity | 7.471 | air | stop |
| 8 | 21.53 | 1.721 | 1.7926 / 45.91 | element 4 |
| 9 | -31.317 | d9 | air |  |
| 10 | 65.851 | 0.8 | 1.7985 / 22.6 | element 5 |
| 11 | 6.992 | 0.1 | air |  |
| 12 | 6.038 | 2.772 | 1.5251 / 56.38 | element 6 |
| 13 | -37.83 | 2.24 | air | asphere |
| 14 | infinity | 2 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.7244E-04 | 1.5081E-05 | -1.8789E-07 | 6.5368E-10 |
| 2 | 0 | -7.1541E-04 | 7.663E-06 | 4.1941E-07 | -1.0107E-08 |
| 5 | 0 | 3.3144E-04 | 4.7309E-05 | -1.0852E-05 | 6.7862E-07 |
| 6 | 0 | 7.1541E-04 | 6.4576E-05 | -1.2229E-05 | 7.4861E-07 |
| 13 | 0 | 1.1793E-03 | 9.6628E-06 | 3.2872E-07 | 4.5109E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 13.8 | mm | 0.0552 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.3 | mm | 0.0692 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
