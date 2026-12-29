# Camera lens, 4 elements, 1 mm, f/5.6

- lens: US6900948B2/embodiment-1
- source: US6900948B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 27.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens". It has 4 elements
and 4 aspheric surfaces. The focal length is 1 mm at f/5.6, with a half field of 27.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3086 | 1.84666 / 23.8 | element 1 |
| 2 | -3.2559 | 0.3039 | air |  |
| 3 | -0.6308 | 0.3647 | 1.4902 / 57.5 | element 2, asphere |
| 4 | -0.7521 | 0.3039 | air | asphere |
| 5 | infinity | 0.1851 | air | stop |
| 6 | -1.1089 | 0.6171 | 1.755 / 52.3 | element 3 |
| 7 | -0.6427 | 0.0386 | air |  |
| 8 | 0.5487 | 0.216 | 1.4902 / 57.5 | element 4, asphere |
| 9 | 0.4925 | 0.65 | air | asphere |
| 10 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.003578 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.5524 | 6.4254E-01 | 2.4019E+00 | -3.6405E+01 | 1.2533E+02 |
| 4 | -1.5595 | 1.1983E+00 | 2.0452E-02 | -5.7465E+01 | 4.3456E+02 |
| 8 | -1.7474 | 9.8797E-01 | -1.3241E+01 | 4.3421E+01 | -1.2155E+02 |
| 9 | -1.7306 | 1.8609E+00 | -2.0026E+01 | 4.7826E+01 | -6.5347E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the signs of two exponents are lost in the text. The A4 of surfaces 3 and 8 are printed
  as "-6.4254 E1" and "-9.8797 E1". They are read as 6.4254E-1 and 9.8797E-1, like the values of
  Embodiment 2 (6.4654E-1 and 9.7333E-1), and then the lens focuses.
