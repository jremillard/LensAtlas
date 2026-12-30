# Camera lens, 7 elements, 94.4 mm, f/4.6

- lens: US5303087A/example-4
- source: US5303087A
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 94.4
- f_number: 4.6
- half_field_deg: 30
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type lens". It has 7 elements
and 3 aspheric surfaces. The focal length is 94.4 mm at f/4.6, with a half field of 30 degrees.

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
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 406.18 | 4 | 1.49375 / 57.4 | element 1, asphere |
| 2 | 2292.66 | 0.2 | air |  |
| 3 | 170.63 | 4 | 1.77621 / 49.6 | element 2 |
| 4 | 39.16 | 15.59 | air |  |
| 5 | 102.2 | 6.7 | 1.85501 / 23.9 | element 3 |
| 6 | 352.35 | 44.14 | air |  |
| 7 | -1322.39 | 3 | 1.49375 / 57.4 | element 4, asphere |
| 8 | -456.88 | 36.53 | air | asphere |
| 9 | -86.71 | 5 | 1.81265 / 25.4 | element 5 |
| 10 | 794.36 | 0.99 | air |  |
| 11 | -497.15 | 5.53 | 1.69979 / 55.5 | element 6 |
| 12 | -66.25 | 0.2 | air |  |
| 13 | 394.22 | 6.33 | 1.69979 / 55.5 | element 7 |
| 14 | -99.92 | 182.000443 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.549E-07 | -2.138E-10 | 2.87E-14 | 7.951E-18 |
| 7 | 0 | 2.375E-07 | -3.144E-10 | -4.585E-11 | 1.248E-13 |
| 8 | 0 | 3.988E-07 | -3.102E-09 | -2.801E-11 | 9.074E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 94.4 | mm | 0.378 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. The glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.77621 / 49.6 is the glass with 1.77250
  at the d line.
