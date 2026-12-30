# Zoom lens, 9 elements, 36.5 to 101.999 mm, f/2.92 to 5.89

- lens: US5182673A/embodiment-5
- source: US5182673A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.5 to 101.999
- f_number: 2.92 to 5.89
- half_field_deg: 31.8 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 3 aspheric surfaces. The focal length is 36.5 to 101.999 mm at f/2.92 to 5.89,
with a half field of 31.8 to 11.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 36.5 | 2.92 | 31.8 | 28.514 | 7.253978 |
| 2 | 60 | not given | not given | 11.517 | 17.18914 |
| 3 | 101.999 | 5.89 | 11.75 | 0.646 | 34.94765 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.786 | 0.945 | 1.834 / 37.34 | element 1, asphere |
| 2 | 29.381 | 1.237 | air |  |
| 3 | 33.157 | 3.954 | 1.84666 / 23.83 | element 2 |
| 4 | 229.379 | d4 | air |  |
| 5 | 19.893 | 5.372 | 1.59181 / 58.31 | element 3 |
| 6 | -46.078 | 0.8 | 1.835 / 42.98 | element 4 |
| 7 | -211.03 | 0.8 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 23.248 | 3.218 | 1.48749 / 70.44 | element 5, asphere |
| 10 | -128.429 | 1.178 | air |  |
| 11 | -60.671 | 1.095 | 1.834 / 37.34 | element 6 |
| 12 | 14.567 | 0.101 | air |  |
| 13 | 14.697 | 8.586 | 1.5213 / 52.78 | element 7 |
| 14 | -34.238 | 22.249 | air |  |
| 15 | -13.852 | 0.791 | 1.603 / 65.48 | element 8, asphere |
| 16 | 135.446 | 3.44 | 1.84666 / 23.83 | element 9 |
| 17 | -77.71 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.071674 | 3.221728E-07 | 4.065251E-09 | -1.096925E-11 | 1.113897E-14 |
| 9 | -0.640719 | -1.052945E-05 | -4.057532E-08 | 9.494987E-11 | -9.978813E-13 |
| 15 | -0.241523 | -2.499751E-06 | 1.21563E-07 | -1.683378E-09 | 3.317575E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5 | mm | 0.146 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 101.999 | mm | 0.408 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
