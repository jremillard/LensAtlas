# Zoom lens, 8 elements, 5.9 mm, f/3.6

- lens: US7388716B2/example-4
- source: US7388716B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.9
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable magnification optical system and
imaging device". It has 8 elements and 3 aspheric surfaces. The focal length is 5.9 mm at f/3.6.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.585 | 0.8 | 1.85 / 40.04 | element 1 |
| 2 | 4.273 | 1.336 | air | asphere |
| 3 | 6.053 | 1.184 | 1.81197 / 22.94 | element 2 |
| 4 | 11.035 | 11.182 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.657 | 2.057 | 1.85 / 40.04 | element 3, asphere |
| 7 | -6.909 | 0.71 | 1.69494 / 26.86 | element 4 |
| 8 | 3.529 | 0.621 | air |  |
| 9 | 15.327 | 0.751 | 1.78142 / 40.2 | element 5 |
| 10 | -35.607 | 5.761 | air |  |
| 11 | -14.916 | 0.7 | 1.7985 / 22.6 | element 6 |
| 12 | -63.383 | 0.1 | air |  |
| 13 | 13.874 | 1.738 | 1.73811 / 52.14 | element 7, asphere |
| 14 | -16.084 | 0.856 | air |  |
| 15 | -22.775 | 0.7 | 1.71389 / 53.05 | element 8 |
| 16 | -21.64 | 0.2 | air |  |
| 17 | infinity | 0.5 | 1.54426 / 69.6 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.4563934E-04 | -7.4479702E-05 | 5.1195118E-06 | -3.9929835E-07 |
| 6 | 0 | -8.0627399E-04 | -2.1139129E-05 | -4.0303591E-06 | 8.5711769E-08 |
| 13 | 0 | -1.7363871E-04 | -1.3218326E-06 | 3.2770081E-07 | -9.0176967E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.9 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 10, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
