# Camera lens, 12 elements, 74.98 mm

- lens: US7446944B2/lens-table-3
- source: US7446944B2
- example: Lens table 3, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 74.98
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Carl Zeiss AG from the patent "Objective lens". It has 12 elements and one aspheric
surface. The focal length is 74.98 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -755.31 | 7.8 | 1.51635 / 64.14 | element 1 |
| 3 | 74.452 | 11 | air |  |
| 4 | -446.68 | 4.5 | 1.51682 / 64.17 | element 2 |
| 5 | 68.786 | 15.1 | 1.62017 / 63.48 | element 3 |
| 6 | -403.88 | 5.76 | air |  |
| 7 | 103.66 | 14 | 1.43876 / 94.99 | element 4 |
| 8 | -233.75 | 5.41 | air |  |
| 9 | 67.803 | 12.9 | 1.49702 / 81.54 | element 5 |
| 10 | 453.16 | 16.753 | air |  |
| 11 | 70.795 | 11.85 | 1.71705 / 47.93 | element 6 |
| 12 | -202.42 | 11.5 | 1.65416 / 39.63 | element 7 |
| 13 | 81.752 | 6.413 | air |  |
| 14 | infinity | 2.67 | air | stop |
| 15 | -260.53296 | 3.6 | 1.71743 / 29.51 | element 8, asphere |
| 16 | 37.047 | 8.9 | air |  |
| 17 | -35.227 | 3.6 | 1.61664 / 36.63 | element 9 |
| 18 | 52.708 | 10.2 | 1.78805 / 47.37 | element 10 |
| 19 | -53.088 | 0.2 | air |  |
| 20 | -202.42 | 5.7 | 1.81605 / 46.62 | element 11 |
| 21 | -63.096 | 0.2 | air |  |
| 22 | 50.119 | 7 | 1.49702 / 81.54 | element 12 |
| 23 | 1295.7 | 36.153 | air |  |
| 24 | infinity | -0.003673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -3.750E-06 | 3.704E-10 | -5.545E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 74.98 | mm | 0.3 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first aspheric constant of surface 15 is printed as +3.750 x 10^-6. With this sign the light
  does not come together at f/2.4 (a blur of more than 0.06 mm). With the minus sign the blur falls
  to 0.01 mm on the axis and 0.02 mm in the field, so the minus sign is used here. An earlier
  version of this file had lost this constant and gave the other two to the wrong powers.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
