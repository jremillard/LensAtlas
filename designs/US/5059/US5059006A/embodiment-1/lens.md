# Zoom lens, 10 elements, 36 to 102 mm, f/3.23 to 7.7

- lens: US5059006A/embodiment-1
- source: US5059006A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.23 to 7.7
- half_field_deg: 31.7 to 11.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company Ltd. from the patent "Compact zoom lens". It has 10 elements and 3
aspheric surfaces. The focal length is 36 to 102 mm at f/3.23 to 7.7, with a half field of 31.7 to
11.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d14 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.23 | 31.7 | 13.144 | 12.969 | 4.846534 |
| 2 | 60.597 | not given | not given | 8.223 | 3.897 | 31.78888 |
| 3 | 102 | 7.7 | 11.95 | 0.293 | 0.919 | 63.56331 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.377 | 1.4 | 1.755 / 52.3 | element 1 |
| 2 | 23.404 | 1.14 | air |  |
| 3 | 25.115 | 4.59 | 1.64769 / 33.8 | element 2 |
| 4 | 1765.771 | d4 | air |  |
| 5 | 21.326 | 3.52 | 1.713 / 53.9 | element 3 |
| 6 | -40.733 | 0.7 | 1.84666 / 23.8 | element 4 |
| 7 | -70.732 | 0.9 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 17.54 | 2.08 | 1.56384 / 60.8 | element 5 |
| 10 | 65.528 | 0.81 | air |  |
| 11 | -41.12 | 3.7 | 1.834 / 37.3 | element 6 |
| 12 | 15.319 | 2.4 | air |  |
| 13 | 32.276 | 2.56 | 1.56384 / 60.8 | element 7 |
| 14 | -21.358 | d14 | air |  |
| 15 | -31.459 | 4.26 | 1.58144 / 40.8 | element 8 |
| 16 | -15.771 | 3.499 | air | asphere |
| 17 | -12.979 | 2.174 | 1.8042 / 46.5 | element 9, asphere |
| 18 | 77.535 | 6.256 | 1.69895 / 30 | element 10 |
| 19 | -50.846 | d19 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 9.244601E-06 | 1.594573E-07 | -1.71558E-09 |
| 17 | 0 | 2.604209E-05 | 1.49654E-07 | -1.165835E-11 |
| 19 | 0 | 4.551905E-07 | -8.629262E-09 | 2.03512E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60.597 | mm | 0.242 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A, B and C are taken as the terms of 4th, 6th and 8th order of the asphere.
- The table was read by an AI from the text of the patent and traced before it was taken.
