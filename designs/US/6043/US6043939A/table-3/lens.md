# Zoom lens, 9 elements, 23.81 to 87.4 mm, f/5.7 to 9.6

- lens: US6043939A/table-3
- source: US6043939A
- example: Table 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.81 to 87.4
- f_number: 5.7 to 9.6
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 9
elements and 4 aspheric surfaces. The focal length is 23.81 to 87.4 mm at f/5.7 to 9.6, with a half
field of 35.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 23.81 | 5.7 | 35.8 | 3 | 8.91 | 4.832538 |
| 2 | 87.4 | 9.6 | not given | 11.94 | 1.75 | 52.987845 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.641 | 4.48 | 1.56006 / 43.9 | element 1 |
| 2 | -51.728 | 1.1 | air |  |
| 3 | -28.101 | 1 | 1.83237 / 38.1 | element 2 |
| 4 | 71.701 | 0.1 | air |  |
| 5 | 9.63 | 1 | 1.49078 / 62 | element 3 |
| 6 | 16.536 | d6 | air |  |
| 7 | infinity | 1.31 | air | stop |
| 8 | -7.321 | 1 | 1.51117 / 64.2 | element 4 |
| 9 | -10.713 | 0.1 | air |  |
| 10 | 15.692 | 2.27 | 1.48749 / 70.4 | element 5 |
| 11 | -16.38 | 0.56 | air |  |
| 12 | -650.774 | 1 | 1.834 / 23.3 | element 6 |
| 13 | 28.169 | 0.5 | air |  |
| 14 | 102.17 | 1.77 | 1.77554 / 29.4 | element 7, asphere |
| 15 | -17.915 | d15 | air | asphere |
| 16 | -9.277 | 1 | 1.49023 / 57.5 | element 8, asphere |
| 17 | -14.553 | 0.1 | air | asphere |
| 18 | -12.882 | 1 | 1.6184 / 60.4 | element 9 |
| 19 | 205.326 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.0055163 | -7.40082E-05 | -1.82828E-07 | -3.529491E-09 | -2.186553E-11 |
| 15 | -0.2693753 | 5.001755E-05 | 3.144153E-07 | 6.444481E-09 | 4.768616E-11 |
| 16 | -1.4029744 | 3.190526E-05 | 7.977442E-08 | -5.269055E-09 | -1.078765E-10 |
| 17 | 0.297336 | -3.196388E-05 | -2.699297E-07 | -9.708231E-10 | -3.817359E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.81 | mm | 0.0952 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 87.4 | mm | 0.35 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
