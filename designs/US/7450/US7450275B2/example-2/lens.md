# Reproduction lens, 6 elements, 66.335 mm, f/5.04

- lens: US7450275B2/example-2
- source: US7450275B2
- example: Example 2, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 66.335
- f_number: 5.04
- half_field_deg: not given
- magnification: -0.23622
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Limited from the patent "Document reading lens, document
reading lens unit, document reader, and image forming apparatus". It has 6 elements and one aspheric
surface. The focal length is 66.335 mm at f/5.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), the Abbe number as printed (d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 302.534 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: object heights up to 152.4.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.99 | 6.78 | 1.88815 / 40.8 | element 1 |
| 2 | 50.214 | 4.813 | air |  |
| 3 | 20.027 | 5.049 | 1.88815 / 40.8 | element 2 |
| 4 | 45.4 | 1.5 | 1.81263 / 25.46 | element 3 |
| 5 | 12.425 | 5.023 | air |  |
| 6 | infinity | 5.991 | air | stop |
| 7 | -30.035 | 1.5 | 1.85505 / 23.78 | element 4, asphere |
| 8 | -39.088 | 4.667 | air |  |
| 9 | -51.307 | 1.5 | 1.85505 / 23.78 | element 5 |
| 10 | -81.273 | 14.461 | 1.66152 / 50.85 | element 6 |
| 11 | -21.11 | 48.9788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 4.32048 | -2.57274E-06 | -7.12063E-09 | 1.81444E-10 | -2.24295E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 66.3353 | mm | 0.265 | printed | lens table of Example 2 in text.md |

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
