# Camera lens, 5 elements, 5.08 mm, f/2.87

- lens: US6239921B1/example-5
- source: US6239921B1
- example: Example 5 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.08
- f_number: 2.87
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 5.08 mm at f/2.87.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.997 | 1.732 | 1.5251 / 56.38 | element 1, asphere |
| 2 | 3.628 | 3.104 | air | asphere |
| 3 | 7.864 | 2.111 | 1.85 / 40.04 | element 2 |
| 4 | -19.144 | 2.661 | air |  |
| 5 | infinity | 1.199 | air |  |
| 6 | -6.265 | 0.75 | 1.7985 / 22.6 | element 3 |
| 7 | 10.028 | 3.138 | 1.7725 / 49.77 | element 4 |
| 8 | -6.424 | 0.317 | air |  |
| 9 | 6.4 | 1.981 | 1.5251 / 56.38 | element 5, asphere |
| 10 | 1633.346 | 1.607 | air |  |
| 11 | infinity | 3.4 | 1.5168 / 64.2 | plate |
| 12 | infinity | 1.998608 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.267E-03 | -5.2617E-05 | 9.7357E-07 |
| 2 | 0 | 3.0439E-04 | -5.5298E-06 | -1.6566E-05 |
| 9 | 0 | -1.0163E-03 | 1.5447E-05 | -1.4079E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.08 | mm | 0.0203 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 7 is printed as 0.028 and taken as 10.028. The printed
  focal length then follows exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
