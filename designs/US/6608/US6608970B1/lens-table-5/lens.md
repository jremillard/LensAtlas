# Zoom lens, 7 elements, 39.33 to 120.63 mm, f/5.6 to 12.8

- lens: US6608970B1/lens-table-5
- source: US6608970B1
- example: Lens table 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 120.63
- f_number: 5.6 to 12.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera using the
same". It has 7 elements and one aspheric surface. The focal length is 39.33 to 120.63 mm at f/5.6
to 12.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.33 | 5.6 | not given | 12 | 7.77682 |
| 2 | 68.8 | 8 | not given | 5.56 | 30.631894 |
| 3 | 120.63 | 12.8 | not given | 1.85 | 70.98993 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.5506 | 2.2 | 1.6223 / 53.17 | element 1 |
| 2 | 116.0868 | 1.5247 | air |  |
| 3 | -17.6875 | 1.404 | 1.834 / 37.16 | element 2 |
| 4 | 22.7073 | 5.5857 | 1.48749 / 70.23 | element 3 |
| 5 | -17.5452 | 1.1363 | air |  |
| 6 | 33.14 | 1 | 1.834 / 37.16 | element 4 |
| 7 | 14.5848 | 3.5547 | 1.60342 / 38.03 | element 5 |
| 8 | -21.2823 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 430.3596 | 1.8046 | 1.52542 / 55.78 | element 6 |
| 11 | 329.2117 | 8.3874 | air | asphere |
| 12 | -10.69 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | -31.3627 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -5.7519E-05 | -1.8709E-07 | -4.448E-09 | 1.1838E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Lens table 5 in text.md |
| f_2 | focal length | position 2 | 68.8 | mm | 0.275 | printed | lens table of Lens table 5 in text.md |
| f_3 | focal length | position 3 | 120.63 | mm | 0.483 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
