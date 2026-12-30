# Zoom lens, 8 elements, 36.502 to 102.011 mm, f/2.86 to 5.89

- lens: US5182673A/embodiment-14
- source: US5182673A
- example: Embodiment 14 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.502 to 102.011
- f_number: 2.86 to 5.89
- half_field_deg: 31.8 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.502 to 102.011 mm at f/2.86 to
5.89, with a half field of 31.8 to 11.9 degrees. The table gives 3 positions.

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
| 1 | 36.502 | 2.86 | 31.8 | 27.494 | 7.046399 |
| 2 | 61.005 | not given | not given | 10.798 | 17.47031 |
| 3 | 102.011 | 5.89 | 11.9 | 0.8 | 34.90278 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -94.788 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 32.72 | 1.478 | air |  |
| 3 | 35.423 | 3.526 | 1.84666 / 23.83 | element 2 |
| 4 | 161.893 | d4 | air |  |
| 5 | 17.416 | 6.092 | 1.51728 / 69.68 | element 3 |
| 6 | -43.366 | 0.8 | 1.7552 / 27.53 | element 4 |
| 7 | -103.785 | 3.408 | air |  |
| 8 | infinity | 1.616 | air | stop |
| 9 | 29.419 | 4.939 | 1.48749 / 70.44 | element 5, asphere |
| 10 | -22.746 | 0.1 | air |  |
| 11 | -23.002 | 0.8 | 1.883 / 40.8 | element 6 |
| 12 | 138.588 | 5.545 | air |  |
| 13 | infinity | 14.545 | air |  |
| 14 | 54.944 | 2.549 | 1.80518 / 25.46 | element 7 |
| 15 | 530.38 | 7.382 | air |  |
| 16 | -12.995 | 0.8 | 1.497 / 81.61 | element 8, asphere |
| 17 | -82.993 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -2.826032 | -1.59268E-05 | -2.02221E-07 | 1.71579E-10 | -8.91756E-12 |
| 16 | -0.68231 | -1.0267E-05 | 3.80139E-08 | -3.14282E-10 | 9.29129E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.502 | mm | 0.146 | printed | Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 61.005 | mm | 0.244 | printed | Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 102.011 | mm | 0.408 | printed | Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is the second diaphragm (a plane without power). The patent says that its opening stays
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
