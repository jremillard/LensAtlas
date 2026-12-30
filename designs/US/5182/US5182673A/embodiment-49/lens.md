# Zoom lens, 9 elements, 36.001 to 102.002 mm, f/2.61 to 5.83

- lens: US5182673A/embodiment-49
- source: US5182673A
- example: Embodiment 49 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.001 to 102.002
- f_number: 2.61 to 5.83
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 2 aspheric surfaces. The focal length is 36.001 to 102.002 mm at f/2.61 to
5.83, with a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 36.001 | 2.61 | 32.05 | 27.281 | 13.355 | 7.073521 |
| 2 | 62.001 | not given | not given | 10.119 | 13.355 | 17.50839 |
| 3 | 102.002 | 5.83 | 11.75 | 0.8 | 13.355 | 33.56599 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -79.579 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 36.942 | 2.235 | air |  |
| 3 | 41.644 | 4.062 | 1.84666 / 23.83 | element 2 |
| 4 | 178.771 | d4 | air |  |
| 5 | 18.505 | 8.169 | 1.56873 / 63.1 | element 3 |
| 6 | -3634.191 | 0.801 | air |  |
| 7 | 21.171 | 3.948 | 1.51728 / 69.68 | element 4, asphere |
| 8 | -298.584 | 0.613 | air |  |
| 9 | -72.611 | 1.764 | 1.878 / 38.2 | element 5 |
| 10 | 13.173 | 7.16 | 1.48749 / 70.44 | element 6 |
| 11 | -31.964 | 1 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -36.43 | 3.51 | 1.84666 / 23.83 | element 7 |
| 14 | -17.118 | 1.4 | air |  |
| 15 | -16.109 | 1 | 1.755 / 52.32 | element 8 |
| 16 | -43.667 | 4.701 | air |  |
| 17 | -14.418 | 1 | 1.755 / 52.32 | element 9, asphere |
| 18 | -35.916 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.84142 | -1.14474E-05 | -7.67207E-08 | -2.37502E-10 | 2.53178E-13 |
| 17 | -0.553246 | -6.53456E-06 | 8.00576E-09 | -2.75367E-10 | 4.4135E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.001 | mm | 0.144 | printed | Embodiment 49 in text.md |
| f_2 | focal length | position 2 | 62.001 | mm | 0.248 | printed | Embodiment 49 in text.md |
| f_3 | focal length | position 3 | 102.002 | mm | 0.408 | printed | Embodiment 49 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 11 is printed as -13.964. Used here: -31.964. It is the only change of one
  number that gives the three printed focal lengths.
- The spaces are for an object at infinity. For 1 m the patent prints d12 = 15.834, 16.092 and
  16.738.
- The table was read by an AI from the text of the patent and traced before it was taken.
