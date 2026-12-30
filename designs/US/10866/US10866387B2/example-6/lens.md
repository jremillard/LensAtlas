# Camera lens, 5 elements, 5.03 mm, f/1.6

- lens: US10866387B2/example-6
- source: US10866387B2
- example: Example 6, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.03
- f_number: 1.6
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system and imaging apparatus".
It has 5 elements and 2 aspheric surfaces. The focal length is 5.03 mm at f/1.6, with a half field
of 37.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.941 | 0.75 | 1.618 / 63.33 | element 1 |
| 2 | 4.196 | 1.38 | air |  |
| 3 | 7.169 | 1.58 | 1.95906 / 17.47 | element 2 |
| 4 | 31.066 | 0.54 | air |  |
| 5 | infinity | 0.9 | air | stop |
| 6 | -4.526 | 0.8 | 1.84666 / 23.78 | element 3 |
| 7 | 8.698 | 2.37 | 1.734 / 51.47 | element 4 |
| 8 | -5.748 | 0.15 | air |  |
| 9 | 7.219 | 2.48 | 1.53775 / 74.7 | element 5, asphere |
| 10 | -7.211 | 7.755 | air | asphere |
| 11 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.454985 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | 0 | -7.61483E-04 | -6.6614E-05 | 1.84204E-05 | -2.63382E-06 | 1.80029E-07 | -4.89368E-09 |
| 10 | 0 | 5.05841E-04 | 8.42039E-06 | -8.96945E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.03 | mm | 0.0201 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
