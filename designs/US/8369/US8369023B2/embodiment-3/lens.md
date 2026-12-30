# Camera lens, 10 elements, 4.45 mm, f/3.16

- lens: US8369023B2/embodiment-3
- source: US8369023B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 3.16
- half_field_deg: 20.62
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Lens system and image capturing
device having the same". It has 10 elements and 6 aspheric surfaces. The focal length is 4.45 mm at
f/3.16, with a half field of 20.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.6155 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.874 | 0.9 | 1.92286 / 20.8804 | element 1 |
| 2 | 17.548 | 2.84 | 1.496997 / 81.6084 | element 2 |
| 3 | 55.6 | 0.1 | air |  |
| 4 | 25.753 | 2.08 | 1.823971 / 44.9902 | element 3, asphere |
| 5 | 91 | 0.804 | air | asphere |
| 6 | -277.233 | 0.6 | 1.884126 / 40.5408 | element 4 |
| 7 | 6.255 | 2.4 | air |  |
| 8 | -40.582 | 0.5 | 1.792856 / 47.8723 | element 5, asphere |
| 9 | 9.858 | 0.26 | air | asphere |
| 10 | 9.32 | 1.72 | 1.92286 / 20.8804 | element 6 |
| 11 | 99 | 13.178 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 4.617 | 1.61 | 1.582273 / 51.5338 | element 7, asphere |
| 14 | -14.455 | 0.12 | air | asphere |
| 15 | 5.622 | 1.33 | 1.660467 / 58.0682 | element 8 |
| 16 | -100 | 0.47 | 1.852471 / 27.4978 | element 9 |
| 17 | 3.234 | 4.121 | air |  |
| 18 | 30.373 | 1.76 | 1.6935 / 53.2008 | element 10, conic |
| 19 | -14 | 3.122 | air | conic |
| 20 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 0.5 | 1.516798 / 64.1983 |  |
| 23 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.65396 | -5.364244E-06 | 1.019051E-08 | 0 | 0 |
| 5 | -50 | -3.995928E-06 | 1.324739E-08 | 0 | 0 |
| 8 | -17.47272 | -5.380284E-04 | 6.459203E-05 | -1.826165E-06 | 2.207213E-08 |
| 9 | -9.67537 | 6.443796E-04 | 3.352423E-05 | -8.687407E-07 | 0 |
| 13 | -0.82493 | 3.811616E-04 | -6.217054E-06 | 1.928185E-05 | -3.307176E-07 |
| 14 | -9.84891 | 7.199459E-04 | 5.683928E-06 | 1.919705E-05 | 0 |
| 18 | -35.221432 | 0 | 0 | 0 | 0 |
| 19 | 0.97896 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 17, 19 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
