# Zoom lens, 9 elements, 5.3 to 15.3 mm, f/3.8 to 4.1

- lens: US6101043A/example-2
- source: US6101043A
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 15.3
- f_number: 3.8 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 6
aspheric surfaces. The focal length is 5.3 to 15.3 mm at f/3.8 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.3 | 3.8 | not given | 0.6 | 7.418 | 3.142 | 1.206 | 2.415496 |
| 2 | 9.2 | 3.95 | not given | 4.439 | 3.578 | 2.287 | 2.061 | 2.468758 |
| 3 | 15.3 | 4.1 | not given | 7.518 | 0.5 | 1.757 | 2.591 | 2.488292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.662 | 0.75 | 1.84666 / 23.82 | element 1 |
| 2 | 9.499 | 0.176 | air |  |
| 3 | 9.726 | 2.869 | 1.7725 / 49.77 | element 2 |
| 4 | 1208.226 | d4 | air |  |
| 5 | -173.591 | 0.55 | 1.7725 / 49.77 | element 3 |
| 6 | 6.399 | 1.275 | air |  |
| 7 | -40.319 | 0.6 | 1.7725 / 49.77 | element 4, asphere |
| 8 | 6.348 | 0.116 | air | asphere |
| 9 | 7.236 | 1.313 | 1.84666 / 23.82 | element 5 |
| 10 | 70.504 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 2.954 | 1.299 | 1.7725 / 49.77 | element 6, asphere |
| 13 | 6.854 | 0.5 | 1.84666 / 23.82 | element 7 |
| 14 | 3.296 | d14 | air | asphere |
| 15 | 5.968 | 2.1 | 1.51728 / 69.43 | element 8, asphere |
| 16 | -5.999 | 0.138 | air | asphere |
| 17 | -5.519 | 0.6 | 1.80518 / 25.43 | element 9 |
| 18 | -8.35 | d18 | air |  |
| 19 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.3314E-03 | 1.2578E-04 | -2.9071E-06 | 0 | 0 |
| 8 | 0 | -1.9343E-03 | 1.1548E-04 | -1.866E-06 | 0 | 0 |
| 12 | 0 | -8.7387E-04 | -7.6491E-04 | 4.4346E-04 | -8.3383E-05 | 0 |
| 14 | 0 | 2.9659E-03 | -8.6284E-05 | 6.2922E-04 | -9.1345E-05 | 0 |
| 15 | 0 | -1.7705E-03 | -1.0599E-04 | -1.6088E-05 | 2.364E-06 | -2.8239E-07 |
| 16 | 0 | 6.9986E-04 | -6.8554E-05 | -1.6895E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 15.3 | mm | 0.0612 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
