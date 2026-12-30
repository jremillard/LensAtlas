# Camera lens, 6 elements, 7.926 mm, f/2.84

- lens: US7440196B2/example-4
- source: US7440196B2
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.926
- f_number: 2.84
- half_field_deg: 29.86
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Image forming optical system and image
pickup apparatus using the same". It has 6 elements and one aspheric surface. The focal length is
7.926 mm at f/2.84, with a half field of 29.86 degrees.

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
- Half field: 29.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.342 | 0.55 | 1.51633 / 64.14 | element 1 |
| 2 | 3.901 | 0.53 | air |  |
| 3 | 6.666 | 1.27 | 2.0033 / 28.27 | element 2 |
| 4 | -19.454 | 0.71 | air |  |
| 5 | infinity | 0.33 | air | stop |
| 6 | 5.582 | 0.92 | 1.816 / 46.62 | element 3 |
| 7 | -4.442 | 0.01 | 1.56384 / 60.67 | element 4 |
| 8 | -4.442 | 0.5 | 1.80518 / 25.42 | element 5 |
| 9 | 3.935 | 0.54 | air |  |
| 10 | -36.446 | 1.8 | 1.8061 / 40.92 | element 6, asphere |
| 11 | -5.838 | 5.77 | air |  |
| 12 | infinity | 1 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -2.15144E-03 | 3.10333E-03 | -1.26224E-03 | 1.80639E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.926 | mm | 0.0317 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
