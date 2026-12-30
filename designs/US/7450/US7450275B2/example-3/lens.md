# Reproduction lens, 6 elements, 66.283 mm, f/4.98

- lens: US7450275B2/example-3
- source: US7450275B2
- example: Example 3, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 66.283
- f_number: 4.98
- half_field_deg: not given
- magnification: -0.23622
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Limited from the patent "Document reading lens, document
reading lens unit, document reader, and image forming apparatus". It has 6 elements and one aspheric
surface. The focal length is 66.283 mm at f/4.98.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), the Abbe number as printed (d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 296.728 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: object heights up to 152.4.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.161 | 8.988 | 1.81184 / 33.27 | element 1 |
| 2 | 70.228 | 3.234 | air |  |
| 3 | 22.506 | 7.007 | 1.71615 / 53.94 | element 2 |
| 4 | 123.541 | 1.5 | 1.76857 / 26.61 | element 3 |
| 5 | 12.813 | 6.576 | air |  |
| 6 | infinity | 5.499 | air | stop |
| 7 | -26.294 | 1.5 | 1.69416 / 31.16 | element 4, asphere |
| 8 | -33.279 | 3.96 | air |  |
| 9 | -49.907 | 1.5 | 1.85505 / 23.78 | element 5 |
| 10 | -74.04 | 12.047 | 1.71615 / 53.94 | element 6 |
| 11 | -20.358 | 54.3185 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 4.07646 | 1.24279E-06 | 6.5301E-08 | -6.71611E-10 | 6.54857E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 66.283 | mm | 0.265 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.23622, like the distance of the
  image.
- Index: the patent prints indices at the d and the e line. The focal length is that of the e line,
  so those are used.
