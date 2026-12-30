# Zoom lens, 9 elements, 36 to 101.997 mm, f/2.59 to 5.83

- lens: US5182673A/embodiment-51
- source: US5182673A
- example: Embodiment 51 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.997
- f_number: 2.59 to 5.83
- half_field_deg: 32.3 to 11.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 9 elements and 3 aspheric surfaces. The focal length is 36 to 101.997 mm at f/2.59 to 5.83,
with a half field of 32.3 to 11.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 2.59 | 32.3 | 26.716 | 1 | 8.816 | 8.748284 |
| 2 | 61.999 | not given | not given | 9.92 | 7 | 2.816 | 18.67935 |
| 3 | 101.997 | 5.83 | 11.7 | 0.8 | 8.816 | 1 | 33.95716 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.449 | 1 | 1.883 / 40.8 | element 1 |
| 2 | 39.714 | 0.844 | air |  |
| 3 | 41.598 | 4.89 | 1.84666 / 23.83 | element 2 |
| 4 | 1048.754 | d4 | air |  |
| 5 | 20.355 | 8.725 | 1.51728 / 69.68 | element 3, asphere |
| 6 | -131.935 | 0.8 | air |  |
| 7 | 22.74 | 3.957 | 1.497 / 81.61 | element 4, asphere |
| 8 | -74.614 | 0.632 | air |  |
| 9 | -42.562 | 1 | 1.878 / 38.2 | element 5 |
| 10 | 18.87 | 10.282 | 1.48749 / 70.44 | element 6 |
| 11 | -21.821 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -129.987 | 3.496 | 1.84666 / 23.83 | element 7 |
| 14 | -18.338 | 0.1 | air |  |
| 15 | -21.509 | 1 | 1.883 / 40.8 | element 8 |
| 16 | -1737.54 | 6.969 | air |  |
| 17 | -10.739 | 1 | 1.755 / 52.3 | element 9, asphere |
| 18 | -31.08 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.029427 | 3.40132E-06 | 4.98623E-09 | -1.30319E-11 | -1.9272E-15 |
| 7 | -1.311644 | -1.7988E-05 | -8.67239E-08 | -6.90676E-10 | 2.39123E-12 |
| 17 | -0.237038 | 3.81717E-06 | 1.46382E-07 | -1.66607E-09 | 8.33783E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 51 in text.md |
| f_2 | focal length | position 2 | 61.999 | mm | 0.248 | printed | Embodiment 51 in text.md |
| f_3 | focal length | position 3 | 101.997 | mm | 0.408 | printed | Embodiment 51 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
