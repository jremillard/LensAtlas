# Camera lens, 7 elements, 28.8 mm, f/2.89

- lens: US5760973A/example-4
- source: US5760973A
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.8
- f_number: 2.89
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Compact wide-angle lens system". It has 7
elements and one aspheric surface. The focal length is 28.8 mm at f/2.89, with a half field of 36.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.781 | 0.9 | 1.64019 / 33.5 | element 1 |
| 2 | 53.983 | 0.1 | air |  |
| 3 | 13.909 | 3.18 | 1.834 / 37.3 | element 2 |
| 4 | -12.759 | 0.8 | 1.77121 / 26.1 | element 3 |
| 5 | -42.16 | 0.8 | air |  |
| 6 | infinity | 2.59 | air | stop |
| 7 | -10.354 | 0.8 | 1.56606 / 42.9 | element 4 |
| 8 | -27.026 | 0.1 | air |  |
| 9 | 25.935 | 3.51 | 1.834 / 37.3 | element 5 |
| 10 | -7.498 | 0.8 | 1.7144 / 28.5 | element 6 |
| 11 | -42.443 | 1.21 | air |  |
| 12 | -17.345 | 1 | 1.5416 / 48.2 | element 7, asphere |
| 13 | 146.562 | 20.330127 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 3.4096 | -2.4743E-04 | -8.4278E-07 | -4.4788E-08 | 5.6849E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.8 | mm | 0.115 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
