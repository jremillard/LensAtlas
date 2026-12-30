# Zoom lens, 8 elements, 36.5 to 102.002 mm, f/2.88 to 5.89

- lens: US5182673A/embodiment-16
- source: US5182673A
- example: Embodiment 16 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.5 to 102.002
- f_number: 2.88 to 5.89
- half_field_deg: 31.85 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.5 to 102.002 mm at f/2.88 to 5.89,
with a half field of 31.85 to 11.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d15 |
|---|---|---|---|---|---|
| 1 | 36.5 | 2.88 | 31.85 | 28.725 | 7.08855 |
| 2 | 61 | not given | not given | 11.259 | 16.8662 |
| 3 | 102.002 | 5.89 | 11.75 | 0.8 | 33.22464 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -83.405 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 32.25 | 1.214 | air |  |
| 3 | 34.368 | 3.894 | 1.80518 / 25.46 | element 2 |
| 4 | 364.341 | d4 | air |  |
| 5 | 15.709 | 6.746 | 1.48749 / 70.44 | element 3 |
| 6 | -87.196 | 0.8 | 1.84666 / 23.83 | element 4 |
| 7 | -567.432 | 0.8 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 25.807 | 13.495 | 1.48749 / 70.44 | element 5, asphere |
| 10 | -11.141 | 0.8 | 1.883 / 40.8 | element 6 |
| 11 | 1005.622 | 11.431 | air |  |
| 12 | 96.113 | 3.513 | 1.74077 / 27.76 | element 7 |
| 13 | -47.797 | 9.183 | air |  |
| 14 | -12.686 | 0.8 | 1.497 / 81.61 | element 8, asphere |
| 15 | -214.117 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.126719 | -5.80456E-06 | -6.27907E-08 | 4.12196E-10 | -2.31451E-12 |
| 14 | -0.751233 | -1.43314E-05 | -3.24098E-08 | 5.04653E-11 | -7.38436E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5 | mm | 0.146 | printed | Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 61 | mm | 0.244 | printed | Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 102.002 | mm | 0.408 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 15 is printed as -124.117. Used here: -214.117. It is the only change of one
  number that gives the three printed focal lengths (as printed: 36.1, 59.3 and 96.6 mm).
- The Abbe number of the last lens is printed as 27.76. The index 1.497 belongs to a glass with
  81.61, as in the other embodiments; that value is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
