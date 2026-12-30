# Reproduction lens, 6 elements, 67.107 mm, f/4.99

- lens: US7450275B2/example-4
- source: US7450275B2
- example: Example 4, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 67.107
- f_number: 4.99
- half_field_deg: not given
- magnification: -0.23622
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Limited from the patent "Document reading lens, document
reading lens unit, document reader, and image forming apparatus". It has 6 elements and one aspheric
surface. The focal length is 67.107 mm at f/4.99.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), the Abbe number as printed (d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 292.917 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: object heights up to 152.4.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.597 | 11.104 | 1.81184 / 33.27 | element 1 |
| 2 | 92.691 | 5.284 | air |  |
| 3 | 23.384 | 8.43 | 1.74794 / 44.9 | element 2 |
| 4 | 354.805 | 1.5 | 1.81263 / 25.46 | element 3 |
| 5 | 13.374 | 6.93 | air |  |
| 6 | infinity | 4.784 | air | stop |
| 7 | -26.593 | 1.532 | 1.85505 / 23.78 | element 4, asphere |
| 8 | -29.058 | 4.202 | air |  |
| 9 | -45.905 | 1.5 | 1.81263 / 25.46 | element 5 |
| 10 | -79.405 | 12.137 | 1.7469 / 49.22 | element 6 |
| 11 | -20.646 | 52.6218 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 3.42964 | 1.44059E-06 | -3.64007E-09 | 8.73006E-11 | -1.1163E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 67.107 | mm | 0.268 | printed | lens table of Example 4 in text.md |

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
