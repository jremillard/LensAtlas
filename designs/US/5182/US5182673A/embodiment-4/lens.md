# Zoom lens, 9 elements, 36.499 to 101.993 mm, f/2.9 to 5.9

- lens: US5182673A/embodiment-4
- source: US5182673A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.499 to 101.993
- f_number: 2.9 to 5.9
- half_field_deg: 31.8 to 11.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 2 aspheric surfaces. The focal length is 36.499 to 101.993 mm at f/2.9 to 5.9,
with a half field of 31.8 to 11.65 degrees. The table gives 3 positions.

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
| 1 | 36.499 | 2.9 | 31.8 | 28.22 | 7.213207 |
| 2 | 59.997 | not given | not given | 11.568 | 16.97413 |
| 3 | 101.993 | 5.9 | 11.65 | 0.919 | 34.41951 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67.412 | 0.815 | 1.863 / 41.53 | element 1 |
| 2 | 35.934 | 0.925 | air |  |
| 3 | 38.182 | 3.441 | 1.84666 / 23.89 | element 2 |
| 4 | 366.434 | d4 | air |  |
| 5 | 20.555 | 5.581 | 1.603 / 65.48 | element 3 |
| 6 | -41.043 | 0.803 | 1.7725 / 49.6 | element 4 |
| 7 | -102.177 | 1.621 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 24.46 | 3.143 | 1.48749 / 70.21 | element 5, asphere |
| 10 | -157.363 | 0.671 | air |  |
| 11 | -44.969 | 0.897 | 1.874 / 35.26 | element 6 |
| 12 | 18.177 | 0.461 | air |  |
| 13 | 18.583 | 9.994 | 1.5263 / 51.17 | element 7 |
| 14 | -24.705 | 18.06 | air |  |
| 15 | -15.238 | 3.09 | 1.755 / 52.33 | element 8 |
| 16 | 48.195 | 4.294 | 1.84666 / 23.89 | element 9 |
| 17 | -118.121 | d17 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.008267 | -1.348746E-05 | -6.19093E-08 | -1.977751E-10 | -2.7733E-13 |
| 17 | 1.285372 | 5.394611E-07 | -4.647639E-08 | 4.028286E-10 | -7.52923E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.499 | mm | 0.146 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 59.997 | mm | 0.24 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 101.993 | mm | 0.408 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
