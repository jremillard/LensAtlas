# Camera lens, 5 elements, 5.17 mm, f/2.87

- lens: US6239921B1/example-3
- source: US6239921B1
- example: Example 3 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.17
- f_number: 2.87
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 5.17 mm at f/2.87.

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
| 1 | 6.531 | 2.678 | 1.84666 / 23.82 | element 1 |
| 2 | 6.173 | 0.121 | air |  |
| 3 | 7.73 | 1 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 2.587 | 4.829 | air | asphere |
| 5 | infinity | 1.013 | air |  |
| 6 | -89.469 | 0.75 | 1.7985 / 22.6 | element 3 |
| 7 | 6.019 | 3.302 | 1.7725 / 49.77 | element 4 |
| 8 | -6.659 | 1.017 | air |  |
| 9 | 5.852 | 2.872 | 1.5251 / 56.38 | element 5, asphere |
| 10 | 250.706 | 1.017 | air | asphere |
| 11 | infinity | 3.4 | 1.5168 / 64.2 | plate |
| 12 | infinity | 2.000472 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.9248E-03 | -2.2014E-04 | 4.0538E-06 | 0 | 0 |
| 4 | 0 | 7.0371E-03 | 4.5354E-04 | -3.2645E-05 | 0 | 0 |
| 9 | 0 | 6.8906E-04 | 9.9755E-05 | -9.028E-06 | 5.5126E-07 | 0 |
| 10 | 0 | 3.1522E-03 | -5.4614E-05 | 5.2142E-05 | -7.6446E-06 | 4.5022E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.17 | mm | 0.0207 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A4 of surface 9 is printed as 0.68906 x 10^-2 and taken as x 10^-3. Real rays
  then meet; as printed they miss by far.
- The table was read by an AI from the text of the patent and traced before it was taken.
