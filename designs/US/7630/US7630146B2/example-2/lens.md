# Zoom lens, 6 elements, 6.8 to 19.6 mm, f/4.07 to 6

- lens: US7630146B2/example-2
- source: US7630146B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.8 to 19.6
- f_number: 4.07 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens and image pickup apparatus
equipped with same". It has 6 elements and 5 aspheric surfaces. The focal length is 6.8 to 19.6 mm
at f/4.07 to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 4 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 |
|---|---|---|---|---|---|
| 1 | 6.8 | 4.07 | not given | 19.76 | 10.44 |
| 2 | 13.73 | 5.12 | not given | 5.72 | 14.82 |
| 3 | 19.6 | 6 | not given | 1.59 | 18.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.506 | 0.5 | 1.497 / 81.54 | element 1, asphere |
| 2 | 10.856 | 1.15 | 1.84666 / 23.78 | element 2 |
| 3 | 15.277 | d3 | air | asphere |
| 4 | infinity | -0.04 | air | stop |
| 5 | 5.072 | 1.6 | 1.72916 / 54.68 | element 3, asphere |
| 6 | 7.779 | 1.2 | 1.497 / 81.54 | element 4 |
| 7 | 2.734 | 0.5 | air | asphere |
| 8 | 6.852 | 1.75 | 1.72916 / 54.68 | element 5 |
| 9 | -6.086 | 1.35 | 1.94595 / 17.98 | element 6 |
| 10 | -11.713 | d10 | air | asphere |
| 11 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.89517E-04 | -7.97026E-06 | 1.07863E-07 | -7.51442E-10 |
| 3 | 0 | 3.11742E-04 | 0 | -1.84184E-05 | -2.14951E-06 |
| 5 | 0 | -1.00466E-03 | -2.32696E-04 | 3.58215E-05 | -2.14951E-06 |
| 7 | 0 | -4.49538E-03 | -2.06695E-03 | 4.98497E-04 | -6.83344E-05 |
| 10 | 0 | -5.81625E-04 | 8.83885E-05 | -1.84184E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.93 | mm | 0.0477 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.73 | mm | 0.0549 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.31 | mm | 0.0652 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 20.01 | mm | 0.08 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
