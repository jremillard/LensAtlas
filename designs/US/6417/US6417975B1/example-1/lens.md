# Camera lens, 6 elements, 5.5 mm, f/2.87

- lens: US6417975B1/example-1
- source: US6417975B1
- example: Example 1 (table 1) in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 2.87
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 5.5 mm at f/2.87.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.466 | 1 | 1.5251 / 56.38 | element 1, asphere |
| 2 | 2.869 | 2.022 | air | asphere |
| 3 | 8.079 | 1.951 | 1.7725 / 49.77 | element 2 |
| 4 | -9.79 | 2.694 | air |  |
| 5 | infinity | 1.703 | air | stop |
| 6 | -27.83 | 1.99 | 1.5251 / 56.38 | element 3, asphere |
| 7 | -4.334 | 0.167 | air | asphere |
| 8 | -7.673 | 0.75 | 1.75 / 25.14 | element 4 |
| 9 | 9.263 | 3.916 | 1.7725 / 49.77 | element 5 |
| 10 | -7.281 | 1.72 | air |  |
| 11 | infinity | 3.4 | 1.5168 / 64.2 | element 6 |
| 12 | infinity | 2.686695 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.2598E-03 | -5.3772E-04 | 4.0558E-05 | -1.1829E-06 |
| 2 | 0 | 2.3068E-04 | -8.7711E-04 | -3.2225E-05 | 0 |
| 6 | 0 | 1.8957E-04 | 7.57251E-05 | 1.5634E-05 | 0 |
| 7 | 0 | 3.3291E-03 | 9.1104E-05 | 1.9074E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.06 | printed | table 1 in text.md, printed with one decimal |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints +27.830 for the radius of surface 6. It is -27.830: with it the focal length is
  5.55 and all printed ratios follow (F/F2 0.92, F/F345 0.63), and the light is sharp. With the plus
  sign the focal length is 4.78 and F/F345 is 0.74. Examples 3 and 4 have a negative radius here
  too.
- The focal length is printed with one decimal only, 5.5.
- The patent prints the power of ten of A8 of surface 7 as "1010^-4". It is taken as 10^-4, as in
  the other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
