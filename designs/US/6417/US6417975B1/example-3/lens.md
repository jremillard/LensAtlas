# Camera lens, 5 elements, 4.75 mm, f/2.87

- lens: US6417975B1/example-3
- source: US6417975B1
- example: Example 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 2.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.75 mm at f/2.87.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.753 | 1.684 | 1.5251 / 56.38 | element 1, asphere |
| 2 | 3.061 | 3.764 | air | asphere |
| 3 | 8.337 | 2.028 | 1.7725 / 49.77 | element 2 |
| 4 | -14.877 | 2.368 | air |  |
| 5 | infinity | 1.524 | air | stop |
| 6 | -51.018 | 1.858 | 1.5251 / 56.38 | element 3, asphere |
| 7 | -5.136 | 0.672 | air | asphere |
| 8 | -8.525 | 0.75 | 1.7985 / 22.6 | element 4 |
| 9 | 9.772 | 3.775 | 1.7725 / 49.77 | element 5 |
| 10 | -6.594 | 1.336 | air |  |
| 11 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 12 | infinity | 2.339973 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.4597E-03 | -2.903E-04 | 1.3266E-05 | -2.4941E-07 |
| 2 | 0 | 2.6461E-03 | -3.9182E-04 | -3.8071E-05 | 0 |
| 6 | 0 | 5.5997E-04 | 4.1246E-05 | 2.2329E-05 | 0 |
| 7 | 0 | 3.8136E-03 | 1.4206E-04 | 1.7258E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 2, A6. The table gives -3.9182E-03, and this file uses -3.9182E-04
  (another power of ten). Of all changes of one number it makes the picture sharpest: the blur on
  the axis is about 8 times smaller, and over the field about 63 times. The other examples of the
  patent have the power 10^-3 there too.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
