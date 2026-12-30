# Zoom lens, 10 elements, 36.001 to 102.003 mm, f/2.61 to 5.88

- lens: US5182673A/embodiment-35
- source: US5182673A
- example: Embodiment 35 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.001 to 102.003
- f_number: 2.61 to 5.88
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 2 aspheric surfaces. The focal length is 36.001 to 102.003 mm at f/2.61 to
5.88, with a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d18 |
|---|---|---|---|---|---|
| 1 | 36.001 | 2.61 | 32.05 | 24.042 | 7.175407 |
| 2 | 60.6 | not given | not given | 9.461 | 17.53275 |
| 3 | 102.003 | 5.88 | 11.75 | 0.8 | 34.96637 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.523 | 1.2 | 1.883 / 40.8 | element 1 |
| 2 | 31.489 | 1.047 | air |  |
| 3 | 33.625 | 4.798 | 1.84666 / 23.83 | element 2 |
| 4 | 190.541 | d4 | air |  |
| 5 | 19.146 | 7.762 | 1.617 / 62.83 | element 3 |
| 6 | -68285.929 | 0.1 | air |  |
| 7 | 24.454 | 3.766 | 1.59181 / 58.31 | element 4, asphere |
| 8 | -185.395 | 1.029 | air |  |
| 9 | -57.432 | 1.018 | 1.8503 / 32.18 | element 5 |
| 10 | 23.155 | 8.052 | 1.51728 / 69.68 | element 6 |
| 11 | -27.941 | 1.021 | air |  |
| 12 | infinity | 1.218 | air | stop |
| 13 | -51.024 | 9.554 | 1.63636 / 35.34 | element 7 |
| 14 | -10.613 | 1 | 1.883 / 40.8 | element 8 |
| 15 | -47.608 | 7.405 | air |  |
| 16 | -13.103 | 1.2 | 1.755 / 52.32 | element 9, asphere |
| 17 | 248.312 | 4.152 | 1.84666 / 23.83 | element 10 |
| 18 | -39.79 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.846484 | -1.12322E-05 | -4.84492E-08 | -2.69408E-10 | 2.51257E-13 |
| 16 | 0.265859 | 1.88387E-05 | 5.64907E-07 | -7.33958E-09 | 5.52681E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.001 | mm | 0.144 | printed | Embodiment 35 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 35 in text.md |
| f_3 | focal length | position 3 | 102.003 | mm | 0.408 | printed | Embodiment 35 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
