# Camera lens, 6 elements, 4.45 mm, f/2.87

- lens: US6417975B1/example-4
- source: US6417975B1
- example: Example 4 (table 4) in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 2.87
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 4.45 mm at f/2.87.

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
| 1 | -25.047 | 1.835 | 1.5251 / 56.38 | element 1, asphere |
| 2 | 3.236 | 5.109 | air | asphere |
| 3 | 8.334 | 1.991 | 1.7725 / 49.77 | element 2 |
| 4 | -18.189 | 2.129 | air |  |
| 5 | infinity | 1.506 | air | stop |
| 6 | -74.71 | 1.774 | 1.5251 / 56.38 | element 3, asphere |
| 7 | -6.086 | 0.727 | air | asphere |
| 8 | -8.96 | 0.75 | 1.7985 / 22.6 | element 4 |
| 9 | 8.054 | 3.876 | 1.7725 / 49.77 | element 5 |
| 10 | -6.465 | 1.198 | air |  |
| 11 | infinity | 3.4 | 1.5168 / 64.2 | element 6 |
| 12 | infinity | 2.205377 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.9609E-03 | -1.8008E-04 | 5.9843E-06 | -8.1068E-08 |
| 2 | 0 | 2.4791E-03 | -7.2633E-04 | -3.8558E-06 | 0 |
| 6 | 0 | 7.9719E-04 | 2.5473E-05 | 1.9582E-05 | 0 |
| 7 | 0 | 4.1192E-03 | 1.4598E-04 | 1.5095E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | Example 4 (table 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text has "#6.086" for the radius of surface 7. The minus sign was unreadable; with it the
  focal length follows to 4 digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
