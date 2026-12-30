# Zoom lens, 6 elements, 5.6 to 21.2 mm, f/2.95 to 5.27

- lens: US6930839B2/example-5
- source: US6930839B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 21.2
- f_number: 2.95 to 5.27
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens device". It has 6 elements and 6
aspheric surfaces. The focal length is 5.6 to 21.2 mm at f/2.95 to 5.27. The table gives 3
positions.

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
| 1 | 5.6 | 2.95 | not given | 27.324 | 1 | 0.998938 |
| 2 | 16.1 | 4.51 | not given | 5.086 | 13.487 | 0.998525 |
| 3 | 21.2 | 5.27 | not given | 2.21 | 19.631 | 0.999037 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.852 | 1.2 | 1.4931 / 83.58 | element 1, asphere |
| 2 | 7.943 | d2 | air | asphere |
| 3 | 9.089 | 2.617 | 1.7545 / 51.57 | element 2 |
| 4 | -26.827 | 1.22 | air |  |
| 5 | -45.076 | 0.8 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 18.718 | 1.188 | air | asphere |
| 7 | infinity | 8.466 | air | stop |
| 8 | 19.274 | 1.71 | 1.76213 / 50.28 | element 4 |
| 9 | -79.564 | d9 | air |  |
| 10 | 19.602 | 0.8 | 1.7985 / 22.6 | element 5 |
| 11 | 6.499 | 0.1 | air |  |
| 12 | 5.624 | 3.076 | 1.5251 / 56.38 | element 6, asphere |
| 13 | 67.25 | 1 | air | asphere |
| 14 | infinity | 2 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.4385E-04 | 2.0445E-05 | -2.2702E-07 | 7.9381E-10 |
| 2 | 0 | -1.0137E-03 | 9.0231E-06 | 4.926E-07 | -1.0596E-08 |
| 5 | 0 | -6.1443E-04 | 4.0451E-05 | -3.8476E-06 | 1.8991E-07 |
| 6 | 0 | -2.8745E-04 | 5.8066E-05 | -5.4298E-06 | 2.7306E-07 |
| 12 | 0 | 6.5072E-04 | -3.0424E-04 | 2.8044E-05 | -1.2221E-06 |
| 13 | 0 | 2.7656E-03 | -4.5141E-04 | 3.3907E-05 | -1.2549E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 16.1 | mm | 0.0644 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 21.2 | mm | 0.0848 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
