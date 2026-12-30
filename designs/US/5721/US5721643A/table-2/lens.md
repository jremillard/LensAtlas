# Zoom lens, 6 elements, 30.8 mm, f/3.6

- lens: US5721643A/table-2
- source: US5721643A
- example: Table 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.8
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 30.8 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.717 | 3.3 | 1.834 / 37.34 | element 1 |
| 2 | -37.495 | 0.1 | air |  |
| 3 | 104.662 | 4.5 | 1.48749 / 70.44 | element 2 |
| 4 | -30.222 | 2.087 | air |  |
| 5 | 13.815 | 1.75 | 1.84666 / 23.82 | element 3, asphere |
| 6 | 11.971 | 1.95 | air | asphere |
| 7 | -71.35 | 6.65 | 1.48749 / 70.44 | element 4 |
| 8 | -10.889 | 15.03 | air |  |
| 9 | -35.987 | 3.823 | 1.5834 / 30.23 | element 5, asphere |
| 10 | -15.62 | 1.64 | air | asphere |
| 11 | -10.902 | 0.8 | 1.8042 / 46.5 | element 6 |
| 12 | -71123.744 | 5.603346 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.2982E-04 | -4.9704E-06 | 3.8381E-10 | 2.4522E-10 | -2.2912E-11 |
| 6 | 0 | -5.8531E-05 | -7.5738E-06 | 9.5197E-08 | -1.598E-09 | -1.8443E-11 |
| 9 | 0 | 4.3632E-04 | 1.3666E-05 | -2.1365E-07 | 2.6723E-09 | -2.6069E-11 |
| 10 | 0 | 2.5933E-04 | -1.615E-06 | 2.3579E-07 | 7.8901E-11 | -1.1886E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.8 | mm | 0.123 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
