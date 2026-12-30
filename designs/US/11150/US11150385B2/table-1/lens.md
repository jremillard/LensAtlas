# Telephoto lens, 13 elements, 102.128 mm, f/1.45

- lens: US11150385B2/table-1
- source: US11150385B2
- example: Table 1, in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.128
- f_number: 1.45
- half_field_deg: 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical device comprising
optical system, and method for manufacturing optical system". It has 13 elements and one aspheric
surface. The focal length is 102.128 mm at f/1.45, with a half field of 11.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.9455 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.4117 | 7.081 | 1.59349 / 67 | element 1 |
| 2 | -997.0519 | 0.1 | air |  |
| 3 | 96.8569 | 9.766 | 1.49782 / 82.57 | element 2 |
| 4 | -2499.531 | 0.1 | air |  |
| 5 | 64.1629 | 13.758 | 1.49782 / 82.57 | element 3 |
| 6 | -222.0685 | 3.5 | 1.738 / 32.26 | element 4 |
| 7 | 171.0468 | 8.522 | air |  |
| 8 | -136.0808 | 4 | 1.80809 / 22.74 | element 5 |
| 9 | -85.916 | 2.5 | 1.48749 / 70.32 | element 6 |
| 10 | 40.4136 | 15.664 | air |  |
| 11 | 121.4343 | 5.687 | 1.72916 / 54.61 | element 7 |
| 12 | -106.5598 | 0.1 | air |  |
| 13 | 97.9638 | 1.8 | 1.61505 / 35.73 | element 8 |
| 14 | 33.6133 | 6.326 | air |  |
| 15 | infinity | 6.526 | air | stop |
| 16 | -52.4088 | 1.6 | 1.59238 / 35.86 | element 9 |
| 17 | 71.1486 | 3.733 | 1.72916 / 54.61 | element 10 |
| 18 | 478.6138 | 0.1 | air |  |
| 19 | 80.791 | 8.33 | 1.75596 / 49.76 | element 11 |
| 20 | -33.8392 | 1.6 | 1.58128 / 37.4 | element 12 |
| 21 | 61.4158 | 4.724 | 1.89799 / 34.84 | element 13 |
| 22 | -225.3584 | 41.300837 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | 9.931E-07 | -1.978E-09 | 8.134E-12 | -1.116E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.128 | mm | 0.409 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 41.301 | mm | 0.165 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
