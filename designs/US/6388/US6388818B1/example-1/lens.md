# Zoom lens, 12 elements, 1 mm, f/1.65

- lens: US6388818B1/example-1
- source: US6388818B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.65
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 12 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.65, with a half
field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.575 | 0.44 | 1.84666 / 23.8 | element 1 |
| 2 | 9.247 | 0.06 | air |  |
| 3 | 9.301 | 1.5 | 1.603112 / 60.6 | element 2 |
| 4 | -78.48 | 0.05 | air |  |
| 5 | 9.944 | 0.82 | 1.834 / 37.2 | element 3 |
| 6 | 36.274 | 0.27 | air |  |
| 7 | 4.67 | 0.2 | 1.772499 / 49.6 | element 4 |
| 8 | 1.519 | 1.02 | air |  |
| 9 | -5.229 | 0.17 | 1.772499 / 49.6 | element 5 |
| 10 | 4.735 | 0.05 | air |  |
| 11 | 3.086 | 0.65 | 1.84666 / 23.8 | element 6 |
| 12 | -26.842 | 0 | air |  |
| 13 | -7.296 | 0.17 | 1.882997 / 40.8 | element 7 |
| 14 | 348.989 | 10.82 | air |  |
| 15 | infinity | 0.35 | air | stop |
| 16 | 9.665 | 0.8 | 1.583126 / 59.4 | element 8, asphere |
| 17 | -6.913 | 0.05 | air |  |
| 18 | 8.764 | 0.62 | 1.603112 / 60.6 | element 9 |
| 19 | -9.686 | 0.16 | air |  |
| 20 | -4.597 | 0.2 | 1.834807 / 42.7 | element 10 |
| 21 | 78.14 | 4.6 | air |  |
| 22 | 3.922 | 0.17 | 1.805181 / 25.4 | element 11 |
| 23 | 2.273 | 0.9 | 1.583126 / 59.4 | element 12 |
| 24 | -6.595 | 1.15 | air | asphere |
| 25 | infinity | 0.87 | 1.51633 / 64.2 |  |
| 26 | infinity | 2.217518 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 2.43687 | 1.06494E-03 | 1.61941E-04 | -2.0675E-05 | 5.70981E-06 |
| 24 | -6.52187 | -2.4631E-04 | -1.12363E-04 | 1.29821E-04 | -6.82885E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 14, 21 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
