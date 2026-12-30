# Zoom lens, 10 elements, 4.43 to 20.408 mm, f/3.21 to 5.07

- lens: US7095564B2/embodiment-3
- source: US7095564B2
- example: Embodiment 3, tables 5 and 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 20.408
- f_number: 3.21 to 5.07
- half_field_deg: 39.53 to 9.51
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, lens unit, camera and portable
information terminal device". It has 10 elements and 4 aspheric surfaces. The focal length is 4.43
to 20.408 mm at f/3.21 to 5.07, with a half field of 39.53 to 9.51 degrees. The table gives 3
positions.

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

| position | focal length | d5 | d11 | d12 | d19 | d21 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 1.2 | 9.461 | 5.981 | 6.838 | 0.8004823 | 3.21 | 39.53 |
| 2 | 9.508 | 7.425 | 3.555 | 3.181 | 9.635 | 0.7995899 | not given | not given |
| 3 | 20.408 | 15.244 | 1.2 | 1 | 11.812 | 0.7999889 | 5.07 | 9.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.161 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 19.891 | 2.78 | 1.62299 / 58.12 | element 2 |
| 3 | 84.365 | 0.1 | air |  |
| 4 | 22.692 | 2.13 | 1.835 / 42.98 | element 3 |
| 5 | 72.957 | d5 | air |  |
| 6 | -188.206 | 0.85 | 1.835 / 42.98 | element 4, asphere |
| 7 | 4.63 | 2.01 | air |  |
| 8 | -95.437 | 0.7 | 1.7725 / 49.62 | element 5 |
| 9 | 11.017 | 0.53 | air |  |
| 10 | 10.46 | 1.85 | 1.80518 / 25.46 | element 6 |
| 11 | -48.637 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 9.091 | 1.8 | 1.58913 / 61.25 | element 7, asphere |
| 14 | 156.328 | 0.1 | air |  |
| 15 | 7.238 | 3.19 | 1.48749 / 70.44 | element 8 |
| 16 | 18.307 | 0.96 | 1.84666 / 23.78 | element 9 |
| 17 | 5.402 | 0.21 | air |  |
| 18 | 6.11 | 2.93 | 1.48749 / 70.44 | element 10 |
| 19 | -14.21 | d19 | air | asphere |
| 20 | infinity | 0.9 | 1.5168 / 64.2 | plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.85002E-04 | -1.1078E-05 | 2.35785E-07 | -2.3416E-09 |
| 11 | 0 | -8.8732E-05 | -1.27509E-05 | 3.86587E-07 | -1.51651E-08 |
| 13 | 0 | -1.86002E-04 | 6.08479E-06 | -3.29644E-07 | 7.59412E-09 |
| 19 | 0 | 9.53034E-04 | 1.41904E-05 | 5.62952E-07 | -2.39245E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | Embodiment 3, tables 5 and 6 in text.md |
| f_2 | focal length | position 2 | 9.508 | mm | 0.038 | printed | Embodiment 3, tables 5 and 6 in text.md |
| f_3 | focal length | position 3 | 20.408 | mm | 0.0816 | printed | Embodiment 3, tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
