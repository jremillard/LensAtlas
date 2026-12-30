# Camera lens, 5 elements, 7.92 mm, f/2.84

- lens: US7440196B2/example-3
- source: US7440196B2
- example: Example 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.92
- f_number: 2.84
- half_field_deg: 29.89
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Image forming optical system and image
pickup apparatus using the same". It has 5 elements and 2 aspheric surfaces. The focal length is
7.92 mm at f/2.84, with a half field of 29.89 degrees.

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
- Half field: 29.885 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.057 | 0.42 | 1.48749 / 70.23 | element 1 |
| 2 | 3.399 | 0.22 | air |  |
| 3 | 6.18 | 0.67 | 2.0033 / 28.27 | element 2 |
| 4 | -14.525 | 0.2 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | -29.64 | 1.39 | 1.816 / 46.62 | element 3 |
| 7 | -2.072 | 0.56 | 1.80518 / 25.42 | element 4 |
| 8 | 7.489 | 1.23 | air |  |
| 9 | -25.033 | 2.26 | 1.8061 / 40.92 | element 5, asphere |
| 10 | -4.326 | 6.96 | air | asphere |
| 11 | infinity | 1 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.2493E-03 | 1.27758E-05 | -2.50583E-08 | 4.34187E-07 |
| 10 | -3.085 | -4.74704E-03 | 9.4535E-05 | -8.87379E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.92 | mm | 0.0317 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
