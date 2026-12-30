# Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.48 to 5.84

- lens: US7110187B2/embodiment-5
- source: US7110187B2
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 29.4
- f_number: 2.48 to 5.84
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus using
the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.12 to 29.4 mm at f/2.48
to 5.84. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6.12 | 2.48 | 24.04 | 4.11 | 1.55 | 1.002992 |
| 2 | 16 | 3.84 | 5.65 | 12.56 | 4 | 1.001386 |
| 3 | 29.4 | 5.84 | 1 | 28.29 | 4.95 | 1.00228 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -162.9635 | 1.1 | 1.77377 / 47.17 | element 1 |
| 2 | 7.0981 | 2.5 | air | asphere |
| 3 | 12.7928 | 2.3 | 1.84666 / 23.78 | element 2 |
| 4 | 31.4308 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 14.3834 | 1.9731 | 1.58913 / 61.25 | element 3, asphere |
| 7 | -37.1198 | 0.1 | air | asphere |
| 8 | 8.1872 | 3.4338 | 1.6968 / 55.53 | element 4 |
| 9 | -12.1414 | 1.8 | 1.801 / 34.97 | element 5 |
| 10 | 5.3637 | 1.2 | air |  |
| 11 | 12.2313 | 2.6 | 1.72916 / 54.68 | element 6 |
| 12 | 46.316 | d12 | air |  |
| 13 | 16.0438 | 2.8931 | 1.48749 / 70.44 | element 7, asphere |
| 14 | -413.3154 | d14 | air | asphere |
| 15 | infinity | 0.95 | 1.54771 / 62.84 | plate |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.21 | -1.9181E-04 | 1.3698E-06 | -1.4998E-07 | 1.3783E-09 |
| 6 | -14.9562 | 5.0864E-04 | -2.0484E-05 | 7.2324E-07 | -3.2492E-08 |
| 7 | -0.1019 | -1.193E-04 | -2.8075E-06 | 1.5052E-07 | -2.1677E-08 |
| 13 | 0 | -1.0783E-03 | 1.0681E-04 | -4.0356E-06 | 6.9484E-08 |
| 14 | 0 | -1.6528E-03 | 1.6592E-04 | -6.3751E-06 | 1.124E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
