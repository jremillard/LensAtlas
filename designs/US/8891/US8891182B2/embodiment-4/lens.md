# Camera lens, 5 elements, 5.086 mm, f/2

- lens: US8891182B2/embodiment-4
- source: US8891182B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.086
- f_number: 2
- half_field_deg: 34.36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Techwin Co., Ltd. from the patent "Wide angle lens and photographing
apparatus including the same". It has 5 elements and one aspheric surface. The focal length is 5.086
mm at f/2, with a half field of 34.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.3592 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.4431 | 1.045 | 1.620409 / 60.3438 | element 1 |
| 2 | 4.3436 | 5.1573 | air |  |
| 3 | -19.0046 | 3 | 1.870422 / 32.8825 | element 2 |
| 4 | -7.7741 | 1.7743 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | 5.9023 | 3 | 1.785897 / 43.9344 | element 3 |
| 7 | -5.303 | 1.0209 | 1.846663 / 23.7848 | element 4 |
| 8 | 5.3373 | 2.7886 | air |  |
| 9 | 15.4371 | 1.6291 | 1.8061 / 40.7 | element 5, asphere |
| 10 | -9.0678 | 2.5587 | air |  |
| 11 | infinity | 2.69 | 1.516798 / 64.1983 |  |
| 12 | infinity | 0.6803 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -9.4083E-04 | 4.6752E-06 | -6.2921E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.0863 | mm | 0.0203 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
