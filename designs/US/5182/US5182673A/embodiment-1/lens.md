# Zoom lens, 10 elements, 36.496 to 101.985 mm, f/3.12 to 6.33

- lens: US5182673A/embodiment-1
- source: US5182673A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.496 to 101.985
- f_number: 3.12 to 6.33
- half_field_deg: 31.5 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 4 aspheric surfaces. The focal length is 36.496 to 101.985 mm at f/3.12 to
6.33, with a half field of 31.5 to 11.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d18 |
|---|---|---|---|---|---|
| 1 | 36.496 | 3.12 | 31.5 | 30.17 | 8.12905 |
| 2 | 61.009 | not given | not given | 12.415 | 18.75381 |
| 3 | 101.985 | 6.33 | 11.75 | 1.795 | 36.51253 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -132.697 | 0.811 | 1.883 / 40.8 | element 1 |
| 2 | 29.272 | 2.023 | air |  |
| 3 | 32.595 | 3.738 | 1.82359 / 24.52 | element 2 |
| 4 | 134.613 | d4 | air |  |
| 5 | 18.131 | 6.338 | 1.62203 / 61.38 | element 3, asphere |
| 6 | -38.166 | 0.8 | 1.87092 / 33.66 | element 4 |
| 7 | -334.457 | 0.715 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 18.398 | 3.952 | 1.497 / 81.6 | element 5 |
| 10 | 531.439 | 2.276 | air |  |
| 11 | -76.803 | 0.8 | 1.87296 / 34.25 | element 6, asphere |
| 12 | 13.536 | 0.351 | air |  |
| 13 | 15.229 | 8.987 | 1.58735 / 39.47 | element 7 |
| 14 | -13.045 | 0.8 | 1.75325 / 52.38 | element 8 |
| 15 | -40.214 | 15.384 | air | asphere |
| 16 | -13.021 | 0.8 | 1.497 / 81.6 | element 9, asphere |
| 17 | 227.475 | 3.068 | 1.64854 / 32.88 | element 10 |
| 18 | -59.992 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.060693 | -1.747204E-06 | -1.219325E-08 | 1.161183E-10 | -1.720309E-14 |
| 11 | 16.956051 | -4.631422E-06 | 9.861092E-09 | 6.670963E-10 | -1.069999E-11 |
| 15 | -2.763672 | 2.439264E-06 | 4.534996E-08 | 1.219346E-09 | -2.231143E-11 |
| 16 | -0.04623 | 1.114557E-05 | 2.040012E-07 | -1.691015E-09 | 9.44247E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.496 | mm | 0.146 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 61.009 | mm | 0.244 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.985 | mm | 0.408 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
