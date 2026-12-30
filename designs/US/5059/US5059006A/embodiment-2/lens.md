# Zoom lens, 10 elements, 36 to 102 mm, f/3.23 to 7.7

- lens: US5059006A/embodiment-2
- source: US5059006A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.23 to 7.7
- half_field_deg: 31.8 to 11.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company Ltd. from the patent "Compact zoom lens". It has 10 elements and 2
aspheric surfaces. The focal length is 36 to 102 mm at f/3.23 to 7.7, with a half field of 31.8 to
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
| 1 | 36 | 3.23 | 31.8 | 13.23 | 12.266 | 7.814413 |
| 2 | 60.597 | not given | not given | 8.31 | 3.194 | 34.75453 |
| 3 | 102 | 7.7 | 11.95 | 0.379 | 0.215 | 66.53695 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.083 | 1.4 | 1.755 / 52.3 | element 1 |
| 2 | 24.354 | 1.14 | air |  |
| 3 | 25.796 | 4.59 | 1.64769 / 33.8 | element 2 |
| 4 | 827.455 | d4 | air |  |
| 5 | 21.205 | 3.52 | 1.713 / 53.9 | element 3 |
| 6 | -42.52 | 0.7 | 1.84666 / 23.8 | element 4 |
| 7 | -77.129 | 0.9 | air |  |
| 8 | infinity | 0.8 | air | stop |
| 9 | 17.643 | 2.08 | 1.56384 / 60.8 | element 5 |
| 10 | 74.787 | 0.81 | air |  |
| 11 | -40.77 | 3.7 | 1.834 / 37.3 | element 6 |
| 12 | 15.448 | 2.4 | air |  |
| 13 | 33.403 | 2.56 | 1.56384 / 60.8 | element 7 |
| 14 | -21.094 | d14 | air |  |
| 15 | -29.037 | 4.098 | 1.58144 / 40.9 | element 8 |
| 16 | -15.564 | 3.572 | air | asphere |
| 17 | -13.129 | 2.174 | 1.8042 / 46.5 | element 9, asphere |
| 18 | 1666.86 | 3.316 | 1.84666 / 23.8 | element 10 |
| 19 | -61.09 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 9.74275E-06 | 1.931299E-07 | -1.966416E-09 |
| 17 | 0 | 2.084409E-05 | 2.096973E-07 | -6.287605E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60.597 | mm | 0.242 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A, B and C are taken as the terms of 4th, 6th and 8th order of the asphere.
- The table was read by an AI from the text of the patent and traced before it was taken.
