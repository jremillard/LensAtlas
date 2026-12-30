# Camera lens, 2 elements, 36.07 mm, f/8

- lens: US5978159A/example-6
- source: US5978159A
- example: Example 6, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.07
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Hybrid photographic objective". It has 2
elements and 3 aspheric surfaces. The focal length is 36.07 mm at f/8.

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
| 1 | infinity | 3.05845 | air | stop |
| 2 | 9.97541 | 2.47667 | 1.49241 / 57.66 | element 1, asphere |
| 3 | 12.9143 | 1.45021 | air |  |
| 4 | -11.88229 | 0 | air | asphere |
| 5 | -11.88196 | 2.24201 | 1.49241 / 57.66 | element 2 |
| 6 | -9.08945 | 33.705022 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.3961E-04 | 4.0138E-06 | 0 | 0 |
| 4 | -0.0186 | -1.3469E-06 | -1.6823E-08 | 4.8156E-10 | -1.3513E-11 |
| 6 | -0.1908 | 7.7812E-05 | -3.3883E-06 | 2.0185E-07 | 2.3491E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.07 | mm | 0.144 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 33.72 | mm | 0.135 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 3 is printed as 12.1943 and taken as 12.9143. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
