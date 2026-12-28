# Camera lens, 10 elements, 56.74 mm, f/1.25

- lens: US9531942B2/example-1
- source: US9531942B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.74
- f_number: 1.25
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 2 aspheric surfaces. The focal length is 56.74 mm at f/1.25, with a half field of
14.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.04 | 2.45 | 1.6968 / 55.5 | element 1 |
| 2 | 226.17 | 0.15 | air |  |
| 3 | 39.651 | 6.2 | 1.497 / 81.6 | element 2 |
| 4 | 122.61 | 0.15 | air |  |
| 5 | 33.611 | 5.1 | 1.497 / 81.6 | element 3 |
| 6 | 66.54 | 0.15 | air |  |
| 7 | 24.239 | 9.93 | 1.497 / 81.6 | element 4 |
| 8 | 33.111 | 0.75 | air |  |
| 9 | 40.57 | 1.19 | 1.68893 / 31.2 | element 5 |
| 10 | 14.632 | 5.82 | air |  |
| 11 | infinity | 9.8 | air | stop |
| 12 | -25.211 | 4.15 | 1.8061 / 40.9 | element 6, asphere |
| 13 | -39.046 | 0.21 | air | asphere |
| 14 | 155.76 | 6.71 | 1.883 / 40.8 | element 7 |
| 15 | -16.669 | 1.08 | 1.64769 / 33.8 | element 8 |
| 16 | 23.016 | 6.43 | 1.883 / 40.8 | element 9 |
| 17 | 130.66 | 0.84 | air |  |
| 18 | 83.297 | 2.12 | 2.00069 / 25.5 | element 10 |
| 19 | 248.43 | 10 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 2.29917 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | -1 | -5.4390191E-06 | 7.6906609E-06 | -1.9892955E-06 | 1.3009389E-07 | 2.1383723E-09 | -3.5100915E-10 | -2.3107027E-11 |
| 13 | -1 | 2.0197209E-05 | 4.6316479E-06 | 1.2763791E-06 | -1.098286E-07 | -9.4499747E-10 | 3.6819654E-10 | 2.2509649E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 12 | -3.4335228E-13 | 5.0905398E-14 | 5.4740741E-15 | 3.1623233E-16 | 9.8821792E-18 | -2.9640085E-19 | -8.1938746E-20 |
| 13 | 2.7190007E-13 | -5.8050703E-14 | -6.2170865E-15 | -3.8573259E-16 | -1.6015358E-17 | -2.0425376E-19 | 4.2635187E-20 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 12 | -8.9348387E-21 | -7.6842542E-22 | -5.8823241E-23 | -4.2010122E-24 |
| 13 | 5.9320562E-21 | 5.4278679E-22 | 4.213798E-23 | 2.9861951E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.74 | mm | 0.227 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.15 | mm | 0.0566 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
