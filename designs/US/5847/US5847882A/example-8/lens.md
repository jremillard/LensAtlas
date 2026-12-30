# Zoom lens, 14 elements, 1 mm, f/1.65

- lens: US5847882A/example-8
- source: US5847882A
- example: Example 8, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.65
- half_field_deg: 31.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 14 elements
and one aspheric surface. The focal length is 1 mm at f/1.65, with a half field of 31.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.031 | 0.29 | 1.846659 / 23.8 | element 1 |
| 2 | 7.255 | 0.17 | air |  |
| 3 | 10.215 | 0.71 | 1.603112 / 60.7 | element 2 |
| 4 | -73.155 | 0.05 | air |  |
| 5 | 5.592 | 0.91 | 1.603112 / 60.7 | element 3 |
| 6 | 56.632 | 0.22 | air |  |
| 7 | 12.094 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.481 | 0.53 | air |  |
| 9 | -2.118 | 0.15 | 1.804 / 46.6 | element 5 |
| 10 | 6.456 | 0.21 | air |  |
| 11 | 5.707 | 0.44 | 1.846659 / 23.8 | element 6 |
| 12 | -5.707 | 6.68 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 25.382 | 0.64 | 1.719995 / 50.3 | element 7 |
| 15 | -4.947 | 0.05 | air |  |
| 16 | 6.79 | 1.18 | 1.719995 / 50.3 | element 8 |
| 17 | -2.463 | 0.17 | 1.846659 / 23.8 | element 9 |
| 18 | -9.436 | 0.52 | air |  |
| 19 | -3.313 | 0.49 | 1.846659 / 23.8 | element 10 |
| 20 | -2.086 | 0.17 | 1.603112 / 60.7 | element 11 |
| 21 | 5.636 | 2.87 | air |  |
| 22 | 9.117 | 0.74 | 1.583126 / 59.4 | element 12 |
| 23 | -3.865 | 0.05 | air | asphere |
| 24 | 2.938 | 0.15 | 1.846659 / 23.8 | element 13 |
| 25 | 1.509 | 0.02 | air |  |
| 26 | 1.542 | 0.98 | 1.518229 / 59 | element 14 |
| 27 | 24.557 | 0.49 | air |  |
| 28 | infinity | 0.91 | 1.51633 / 64.2 |  |
| 29 | infinity | 1.097117 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | -0.518006 | 2.88359E-04 | 1.63206E-04 | 8.64643E-05 | -4.65602E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 12, 18, 21 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
- Misprint corrected: the radius of surface 20 is printed as -20.86 and taken as -2.086. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.
