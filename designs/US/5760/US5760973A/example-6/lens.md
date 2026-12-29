# Camera lens, 8 elements, 28.2 mm, f/2.88

- lens: US5760973A/example-6
- source: US5760973A
- example: Example 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.2
- f_number: 2.88
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Compact wide-angle lens system". It has 8
elements and one aspheric surface. The focal length is 28.2 mm at f/2.88, with a half field of 37.2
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
- Half field: 37.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.593 | 1 | 1.63665 / 33.8 | element 1 |
| 2 | 215.917 | 0.05 | air |  |
| 3 | 15.427 | 3.14 | 1.834 / 37.3 | element 2 |
| 4 | -12.377 | 0.8 | 1.83812 / 24 | element 3 |
| 5 | -29.227 | 1 | air |  |
| 6 | infinity | 2.84 | air | stop |
| 7 | -9.704 | 0.9 | 1.55978 / 44.1 | element 4 |
| 8 | -19.329 | 0.05 | air |  |
| 9 | 30.9 | 4.45 | 1.834 / 37.3 | element 5 |
| 10 | -7.417 | 0.8 | 1.72008 / 28.2 | element 6 |
| 11 | -66.298 | 2.33 | air |  |
| 12 | -12.454 | 0.1 | 1.5194 / 52.1 | element 7, asphere |
| 13 | -10.71 | 0.9 | 1.5168 / 64.2 | element 8 |
| 14 | -66.219 | 17.158935 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 1.6126 | -1.7912E-04 | -5.1823E-07 | -3.9278E-08 | 5.1059E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.2 | mm | 0.113 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
