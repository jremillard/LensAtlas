# Zoom lens, 8 elements, 36.499 to 101.998 mm, f/2.86 to 5.9

- lens: US5182673A/embodiment-17
- source: US5182673A
- example: Embodiment 17 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.499 to 101.998
- f_number: 2.86 to 5.9
- half_field_deg: 31.8 to 11.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.499 to 101.998 mm at f/2.86 to
5.9, with a half field of 31.8 to 11.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d16 |
|---|---|---|---|---|---|
| 1 | 36.499 | 2.86 | 31.8 | 28.163 | 7.13908 |
| 2 | 60.998 | not given | not given | 11.049 | 17.39441 |
| 3 | 101.998 | 5.9 | 11.85 | 0.8 | 34.55877 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -96.368 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 29.333 | 1.143 | air |  |
| 3 | 31.271 | 4.29 | 1.80518 / 25.46 | element 2 |
| 4 | 215.479 | d4 | air |  |
| 5 | 17.287 | 7.163 | 1.497 / 81.61 | element 3 |
| 6 | -49.128 | 0.8 | 1.7552 / 27.53 | element 4 |
| 7 | -89.972 | 3.383 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 26.13 | 5.426 | 1.49831 / 65.13 | element 5, asphere |
| 10 | -22.379 | 0.8 | 1.883 / 40.8 | element 6 |
| 11 | 85.054 | 5.583 | air |  |
| 12 | infinity | 14 | air |  |
| 13 | 55.578 | 2.742 | 1.76182 / 26.55 | element 7 |
| 14 | -1035.661 | 7.107 | air |  |
| 15 | -12.689 | 0.8 | 1.497 / 81.61 | element 8, asphere |
| 16 | -94.418 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.848904 | -1.18325E-05 | -2.24362E-07 | 1.0183E-09 | -1.61258E-11 |
| 15 | -0.740928 | -1.15571E-05 | 1.32849E-08 | -1.08431E-10 | 3.91805E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.499 | mm | 0.146 | printed | Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 60.998 | mm | 0.244 | printed | Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 101.998 | mm | 0.408 | printed | Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is the second diaphragm (a plane without power). The patent says that its opening stays
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
