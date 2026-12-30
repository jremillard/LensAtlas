# Zoom lens, 6 elements, 9 mm, f/2.8

- lens: US4995707A/embodiment-8
- source: US4995707A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 2.8
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 6 elements
and 3 aspheric surfaces. The focal length is 9 mm at f/2.8, with a half field of 22.8 degrees.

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
- Half field: 22.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.241 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 23.3432 | 2.2666 | air |  |
| 3 | 25.9015 | 9.7002 | 1.60729 / 49.19 | element 2 |
| 4 | -104.5797 | 3.024 | air |  |
| 5 | -20.3714 | 0.6877 | 1.863 / 41.53 | element 3 |
| 6 | 16.718 | 7.992 | air | asphere |
| 7 | -28.474 | 2.3071 | 1.84666 / 23.78 | element 4 |
| 8 | -17.0188 | 23.402 | air |  |
| 9 | infinity | 9.3104 | air | stop |
| 10 | -7.4873 | 0.7766 | 1.84666 / 23.78 | element 5 |
| 11 | -14.0521 | 0.5499 | air | asphere |
| 12 | 29.33 | 4.2147 | 1.60311 / 60.7 | element 6 |
| 13 | -8.6399 | 27.214094 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -9.4663E-05 | 2.8317E-07 | -2.8664E-10 | -9.6758E-11 |
| 11 | 0 | 0 | 0 | 8.9389E-08 | -2.3646E-09 |
| 13 | 0 | 2.3731E-04 | 1.2365E-06 | -5.5734E-10 | 5.4788E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 6, 8 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- Misprint corrected: the radius of surface 7 is printed as -38.474 and taken as -28.474. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
