# Zoom lens, 8 elements, 36.499 to 101.996 mm, f/2.87 to 5.9

- lens: US5182673A/embodiment-18
- source: US5182673A
- example: Embodiment 18 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.499 to 101.996
- f_number: 2.87 to 5.9
- half_field_deg: 31.75 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.499 to 101.996 mm at f/2.87 to
5.9, with a half field of 31.75 to 11.9 degrees. The table gives 3 positions.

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
| 1 | 36.499 | 2.87 | 31.75 | 28.523 | 7.274755 |
| 2 | 60.997 | not given | not given | 11.184 | 17.42505 |
| 3 | 101.996 | 5.9 | 11.9 | 0.8 | 34.41487 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89.691 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 30.634 | 1.138 | air |  |
| 3 | 32.793 | 4.196 | 1.80518 / 25.46 | element 2 |
| 4 | 274.523 | d4 | air |  |
| 5 | 16.964 | 10.565 | 1.497 / 81.61 | element 3 |
| 6 | -26.742 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | -42.109 | 0.8 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 25.025 | 3.458 | 1.50378 / 66.89 | element 5, asphere |
| 10 | -28.988 | 0.8 | 1.883 / 40.8 | element 6 |
| 11 | 51.825 | 7.049 | air |  |
| 12 | infinity | 14.911 | air |  |
| 13 | -289.068 | 2.44 | 1.84666 / 23.83 | element 7 |
| 14 | -51.411 | 5.86 | air |  |
| 15 | -11.477 | 0.8 | 1.497 / 81.61 | element 8, asphere |
| 16 | -68.109 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.876639 | -1.35499E-05 | -2.79592E-07 | 9.6254E-10 | -1.73627E-11 |
| 15 | -0.83181 | -1.30114E-05 | -1.11523E-08 | -2.80004E-10 | -7.01864E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.499 | mm | 0.146 | printed | Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 60.997 | mm | 0.244 | printed | Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 101.996 | mm | 0.408 | printed | Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- B and D of surface 9 are printed as +2.795920E-7 and +1.736270E-11. Used here: both with a minus
  sign, as in embodiment 17, which has nearly the same lens. With the printed signs the rays of the
  edge do not come together (8 mm apart at the short end).
- Surface 12 is the second diaphragm (a plane without power). The patent says that its opening stays
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
