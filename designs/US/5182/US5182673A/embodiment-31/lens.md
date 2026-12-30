# Zoom lens, 9 elements, 36 to 102 mm, f/2.76 to 5.83

- lens: US5182673A/embodiment-31
- source: US5182673A
- example: Embodiment 31 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 2.76 to 5.83
- half_field_deg: 32.05 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 2 aspheric surfaces. The focal length is 36 to 102 mm at f/2.76 to 5.83, with
a half field of 32.05 to 11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | 2.76 | 32.05 | 25.9817 | 7.104507 |
| 2 | 60.6 | not given | not given | 10.186 | 17.08978 |
| 3 | 102 | 5.83 | 11.8 | 0.8 | 33.89721 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -78.592 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 34.145 | 1.303 | air |  |
| 3 | 36.812 | 3.613 | 1.84666 / 23.83 | element 2 |
| 4 | 226.72 | d4 | air |  |
| 5 | 20.099 | 7.89 | 1.56138 / 45.23 | element 3 |
| 6 | -37.519 | 0.8 | 1.72342 / 37.99 | element 4 |
| 7 | -86.115 | 2.21 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 23.986 | 5.751 | 1.58904 / 52.93 | element 5, asphere |
| 10 | -22.289 | 1 | 1.84666 / 23.83 | element 6 |
| 11 | 40.092 | 14.407 | air |  |
| 12 | 58.823 | 8.368 | 1.7552 / 27.53 | element 7 |
| 13 | -13.233 | 1 | 1.8475 / 43.03 | element 8 |
| 14 | -175.759 | 5.956 | air |  |
| 15 | -13.661 | 1.2 | 1.755 / 52.32 | element 9, asphere |
| 16 | -36.621 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.846599 | -5.75872E-06 | -2.97417E-08 | -2.93123E-10 | -6.23098E-13 |
| 15 | -0.709678 | -1.7245E-05 | 2.21186E-08 | -5.20274E-10 | 2.24882E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 31 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 31 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 31 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 4 is printed as 266.720. Used here: 226.720. It is the only change of one
  number that gives the three printed focal lengths (as printed: 35.2, 57.1 and 90.4 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
