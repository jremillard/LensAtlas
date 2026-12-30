# Camera lens, 7 elements, 92.7 mm, f/4.6

- lens: US5303087A/example-3
- source: US5303087A
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 92.7
- f_number: 4.6
- half_field_deg: 30.45
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type lens". It has 7 elements
and 4 aspheric surfaces. The focal length is 92.7 mm at f/4.6, with a half field of 30.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.15 | 5.37 | 1.79191 / 25.7 | element 1 |
| 2 | 119.83 | 4 | 1.69979 / 55.5 | element 2 |
| 3 | 34.72 | 9.88 | air |  |
| 4 | 134.42 | 4 | 1.49375 / 57.4 | element 3, asphere |
| 5 | 145.3 | 57.75 | air | asphere |
| 6 | 1913.49 | 3 | 1.49375 / 57.4 | element 4, asphere |
| 7 | -664.75 | 35.46 | air | asphere |
| 8 | -85.98 | 5 | 1.81265 / 25.4 | element 5 |
| 9 | -1914.43 | 0.61 | air |  |
| 10 | -419.57 | 5.84 | 1.69979 / 55.5 | element 6 |
| 11 | -62.3 | 0.2 | air |  |
| 12 | -7065.46 | 5.41 | 1.69979 / 55.5 | element 7 |
| 13 | -91.27 | 182.130883 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 6.445E-06 | 2.324E-09 | -3.611E-12 | 2.252E-15 |
| 5 | 0 | 5.658E-06 | 2.678E-09 | -5.922E-12 | 2.697E-15 |
| 6 | 0 | -2.923E-07 | 7.218E-09 | -1.465E-11 | -2.667E-14 |
| 7 | 0 | 4.681E-07 | 6.221E-09 | -1.444E-11 | -1.708E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 92.7 | mm | 0.371 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. The glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.79191 / 25.7 is the glass with 1.78472
  at the d line.
