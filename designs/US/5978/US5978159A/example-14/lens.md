# Camera lens, 2 elements, 28.4 mm, f/8

- lens: US5978159A/example-14
- source: US5978159A
- example: Example 14, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.4
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Hybrid photographic objective". It has 2
elements and 2 aspheric surfaces. The focal length is 28.4 mm at f/8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.25543 | 7.83781 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 5.6283 | 8.99453 | air |  |
| 3 | infinity | 0.74914 | air | stop |
| 4 | 94.91775 | 0 | air |  |
| 5 | 54.9555 | 16.43054 | 1.52542 / 55.78 | element 2 |
| 6 | -11.73144 | 28.094004 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | -1.5347E-09 | 1.3247E-11 |
| 6 | 0 | 9.1625E-05 | -1.5954E-07 | 5.2916E-09 | 4.1098E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.4 | mm | 0.114 | printed | lens table of Example 14 in text.md |
| bf | paraxial focus from the last surface of the table |  | 27.99 | mm | 0.112 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 5 is printed as 94.9555 and taken as 54.9555. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
