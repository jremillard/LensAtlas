# Zoom lens, 9 elements, 5.97 to 16.89 mm, f/2.62 to 4.56

- lens: US6829102B2/embodiment-10
- source: US6829102B2
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.89
- f_number: 2.62 to 4.56
- half_field_deg: 39.18 to 15.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, and camera and portable information
terminal for utilizing zoom lens". It has 9 elements and 4 aspheric surfaces. The focal length is
5.97 to 16.89 mm at f/2.62 to 4.56, with a half field of 39.18 to 15.54 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.62 | 39.18 | 19.29 | 3.13 | 5.144 | 1.000029 |
| 2 | 10.05 | not given | not given | 7.42 | 7.82 | 5.618 | 0.999561 |
| 3 | 16.89 | 4.56 | 15.54 | 1.51 | 19.07 | 3.11 | 1.000405 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.58 | 1.2 | 1.7725 / 49.62 | element 1 |
| 2 | 8.268 | 2.09 | air |  |
| 3 | 29.59 | 1.2 | 1.8061 / 40.74 | element 2 |
| 4 | 9.261 | 3.24 | air | asphere |
| 5 | 17.404 | 2.11 | 1.76182 / 26.61 | element 3 |
| 6 | 501.306 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 9.217 | 1.9 | 1.834 / 37.34 | element 4, asphere |
| 9 | 28.441 | 1.09 | air |  |
| 10 | 11.494 | 1.45 | 1.80518 / 25.46 | element 5 |
| 11 | 5.703 | 3.28 | 1.497 / 81.61 | element 6 |
| 12 | -10.031 | 0.8 | 1.62004 / 36.3 | element 7 |
| 13 | 9.379 | 0.44 | air |  |
| 14 | 24.724 | 1.85 | 1.70154 / 41.15 | element 8 |
| 15 | -26.923 | d15 | air | asphere |
| 16 | 20.386 | 1.83 | 1.58913 / 61.25 | element 9, asphere |
| 17 | 220.476 | d17 | air |  |
| 18 | infinity | 1.98 | 1.5168 / 64.2 | filter or cover plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -2.955E-04 | -3.47013E-06 | 2.75845E-07 | -1.89585E-08 | 5.22397E-10 | -2.28012E-12 | -1.63935E-13 | 2.2889E-15 |
| 8 | 0 | -6.58062E-05 | 1.14936E-08 | -1.26545E-07 | 3.79974E-09 | 0 | 0 | 0 | 0 |
| 15 | 0 | 2.08131E-04 | 4.65854E-06 | 2.28057E-07 | -2.79019E-09 | 0 | 0 | 0 | 0 |
| 16 | 0 | -4.28029E-06 | 2.20357E-06 | -7.52231E-08 | 1.35906E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 16.89 | mm | 0.0676 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the text gives A10 of surface 4 with a positive power of ten; the minus sign of the
  exponent is lost.
- Misprint: the text prints A8 of surface 4 with a minus sign. With 2.75845E-7, the sign of the
  other embodiments, the light meets in one point; as printed the wide-angle picture is lost.
- Doubtful: the light still does not meet as sharply as in the other embodiments (spot on the axis
  35 to 45 micrometres). Another aspheric term of surfaces 8 or 15 is probably misprinted; which one
  cannot be told from the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
