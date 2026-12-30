# Zoom lens, 4 elements, 40 mm, f/8

- lens: US4726668A/example-6
- source: US4726668A
- example: Example 6, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 8
- half_field_deg: 19.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of short total length". It has 4
elements and one aspheric surface. The focal length is 40 mm at f/8, with a half field of 19.85
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.19 | 4.63 | 1.726 / 53.5 | element 1 |
| 2 | 83.6 | 11.46 | air |  |
| 3 | -62.18 | 2.98 | 1.7552 / 27.5 | element 2 |
| 4 | 49.22 | 5.16 | air |  |
| 5 | 28.72 | 2.97 | 1.6935 / 53.2 | element 3 |
| 6 | -34.4 | 12.7 | air |  |
| 7 | -13.3 | 1.09 | 1.6935 / 53.2 | element 4, asphere |
| 8 | -29.41 | 7.284542 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 6.971E-04 | 6.104E-05 | 7.483E-08 | 1.867E-10 | 2.408E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 3 is printed as -32.18 and taken as -62.18. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.
