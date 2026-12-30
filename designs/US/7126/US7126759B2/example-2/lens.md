# Zoom lens, 15 elements, 17.55 to 53.4 mm, f/2.89

- lens: US7126759B2/example-2
- source: US7126759B2
- example: Example 2, table 2 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 53.4
- f_number: 2.89
- half_field_deg: 41.69 to 15.48
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements and 3
aspheric surfaces. The focal length is 17.55 to 53.4 mm at f/2.89, with a half field of 41.69 to
15.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 2.89 | 41.69 | 43.7307 | 1.35 | 18.8645 | 40.55405 |
| 2 | 30.81 | 2.89 | 25.59 | 16.1123 | 12.5076 | 14.5389 | 43.93971 |
| 3 | 53.4 | 2.89 | 15.48 | 1.75 | 25.5455 | 5.6812 | 55.34013 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.0102 | 2 | 1.62041 / 60.29 | element 1 |
| 2 | 21.3899 | 11.2854 | air |  |
| 3 | 59.7338 | 2 | 1.744429 / 49.55 | element 2 |
| 4 | 32.3245 | 8.1026 | air | asphere |
| 5 | -65.6686 | 1.3 | 1.56907 / 71.31 | element 3 |
| 6 | 96.9021 | 0.2 | air |  |
| 7 | 69.0297 | 3.3904 | 1.80518 / 25.43 | element 4 |
| 8 | 426.3566 | d8 | air |  |
| 9 | 92.4945 | 3.4356 | 1.6779 / 55.34 | element 5, asphere |
| 10 | -186.162 | 0.1 | air |  |
| 11 | -1876.6557 | 1 | 1.80518 / 25.43 | element 6 |
| 12 | 38.6412 | 6 | 1.64 / 59.69 | element 7 |
| 13 | -79.2843 | 4.746 | air |  |
| 14 | 49.2354 | 5.9545 | 1.637055 / 58.25 | element 8, asphere |
| 15 | -123.3871 | d15 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | 121.9585 | 3.6731 | 1.84666 / 23.78 | element 9 |
| 18 | -31.0894 | 1 | 1.804 / 46.58 | element 10 |
| 19 | 35.1118 | 3.2174 | air |  |
| 20 | -26.8809 | 1 | 1.804 / 46.58 | element 11 |
| 21 | -65.7049 | d21 | air |  |
| 22 | -197.0467 | 4.6157 | 1.618 / 63.38 | element 12 |
| 23 | -32.6618 | 0.1 | air |  |
| 24 | 173.9124 | 2.3568 | 1.49782 / 82.52 | element 13 |
| 25 | -118.9824 | 0.1 | air |  |
| 26 | 89.9876 | 5.0362 | 1.49782 / 82.52 | element 14 |
| 27 | -27.9105 | 1 | 1.84666 / 23.78 | element 15 |
| 28 | -77.7117 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | -2.809E-06 | -7.0587E-09 | 1.8521E-11 | -7.692E-14 | 5.467E-17 |
| 9 | 0 | -3.2137E-06 | 3.9454E-09 | -7.5275E-13 | 0 | 0 |
| 14 | 0 | 1.2002E-06 | -2.7278E-09 | 2.2332E-12 | -3.4465E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | Example 2, table 2 in text.md |
| f_2 | focal length | position 2 | 30.81 | mm | 0.123 | printed | Example 2, table 2 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | Example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The space behind surface 13 is printed as 1.0018, which seems to be its value at the shortest
  distance: the lens group in front of it moves for focusing. For an object at infinity it must be
  4.746: this value is calculated from the printed focal lengths. With it all three focal lengths
  fit, and so do the magnifications of the lens groups that the patent prints. Examples 5, 6, 8 and
  11 print a value of this size.
- The table was read by an AI from the text of the patent and traced before it was taken.
