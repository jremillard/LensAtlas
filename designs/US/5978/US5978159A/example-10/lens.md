# Camera lens, 3 elements, 36.14 mm, f/8

- lens: US5978159A/example-10
- source: US5978159A
- example: Example 10, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.14
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Hybrid photographic objective". It has 3
elements and 3 aspheric surfaces. The focal length is 36.14 mm at f/8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | air | stop |
| 2 | 7.87896 | 2.38715 | 1.63854 / 55.38 | element 1, asphere |
| 3 | 22.1627 | 0.93137 | air |  |
| 4 | -5.56618 | 0 | air | asphere |
| 5 | -5.56608 | 0.1 | 1.52288 / 52.5 | element 2 |
| 6 | -5.56608 | 2.60967 | 1.7495 / 35.27 | element 3 |
| 7 | -8.18851 | 33.186155 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 5.8651E-04 | 2.3985E-05 | 2.0588E-06 | 6.2312E-10 |
| 4 | 0 | -7.518E-08 | 6.3634E-10 | 6.5392E-10 | -2.2491E-10 |
| 7 | 0 | 3.4101E-04 | 2.2906E-05 | -2.7705E-07 | 3.6877E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.14 | mm | 0.145 | printed | lens table of Example 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 33.18 | mm | 0.133 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 3 is printed as 20.1627 and taken as 22.1627. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
