# Telephoto lens, 13 elements, 102.618 mm, f/1.44

- lens: US11150385B2/example-3
- source: US11150385B2
- example: Example 3, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.618
- f_number: 1.44
- half_field_deg: 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical device comprising
optical system, and method for manufacturing optical system". It has 13 elements and one aspheric
surface. The focal length is 102.618 mm at f/1.44, with a half field of 11.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.798 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.2969 | 7.671 | 1.59349 / 67 | element 1 |
| 2 | -268.6761 | 0.1 | air |  |
| 3 | 91.7017 | 13.288 | 1.49782 / 82.57 | element 2 |
| 4 | -128.8392 | 3.5 | 1.64769 / 33.72 | element 3 |
| 5 | 203.5546 | 0.1 | air |  |
| 6 | 79.7981 | 8.164 | 1.49782 / 82.57 | element 4 |
| 7 | 1937.332 | 7.857 | air |  |
| 8 | -194.7154 | 2.5 | 1.71999 / 50.27 | element 5 |
| 9 | 117.6763 | 3.032 | air |  |
| 10 | -1433.3956 | 5.2 | 1.80809 / 22.74 | element 6 |
| 11 | -76.3175 | 2.5 | 1.51742 / 52.2 | element 7 |
| 12 | 53.7555 | 14.437 | air |  |
| 13 | 49.941 | 11.096 | 1.88462 / 36.82 | element 8 |
| 14 | -83.5165 | 1.8 | 1.63199 / 34.05 | element 9 |
| 15 | 37.7378 | 7.5 | air |  |
| 16 | infinity | 7.6 | air | stop |
| 17 | -40.8128 | 1.8 | 1.69044 / 27.44 | element 10 |
| 18 | 99.5465 | 8.5 | 1.72916 / 54.61 | element 11 |
| 19 | -55.0436 | 0.1 | air |  |
| 20 | 285.1075 | 1.8 | 1.5539 / 42.19 | element 12 |
| 21 | 41.9042 | 8.5 | 1.80733 / 43.13 | element 13 |
| 22 | -158.9983 | 47.773461 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | 9.463E-07 | 3.76E-10 | -7.363E-13 | 1.038E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.618 | mm | 0.41 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 47.774 | mm | 0.191 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
