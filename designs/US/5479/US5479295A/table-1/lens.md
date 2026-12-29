# Zoom lens, 6 elements, 36.2 mm, f/4.1

- lens: US5479295A/table-1
- source: US5479295A
- example: Table 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.2
- f_number: 4.1
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 6 elements and one
aspheric surface. The focal length is 36.2 mm at f/4.1, with a half field of 30.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.409 | 2.01 | 1.74443 / 49.5 | element 1 |
| 2 | 28.4086 | 1.26 | air |  |
| 3 | -17.501 | 2.01 | 1.744 / 45 | element 2 |
| 4 | 12.7641 | 5.27 | 1.48749 / 70.4 | element 3 |
| 5 | -17.6935 | 0.13 | air |  |
| 6 | 32.7137 | 2.64 | 1.51835 / 60.2 | element 4 |
| 7 | -19.9866 | 2 | air |  |
| 8 | infinity | 11.2227 | air | stop |
| 9 | -42.6036 | 3.14 | 1.81474 / 37 | element 5, asphere |
| 10 | -22.599 | 3.89 | air |  |
| 11 | -11.0016 | 1.51 | 1.77279 / 49.5 | element 6 |
| 12 | -70.6084 | 10.043378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 9 | -2.675 | 2.483E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.2 | mm | 0.145 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 10.037 | mm | 0.0401 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
