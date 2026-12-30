# Zoom lens, 7 elements, 8.21 to 23.63 mm, f/2.82 to 5.02

- lens: US6710934B2/embodiment-8
- source: US6710934B2
- example: Eighth embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.21 to 23.63
- f_number: 2.82 to 5.02
- half_field_deg: 29.5 to 10.705
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 8.21 to 23.63 mm at f/2.82 to 5.02, with a
half field of 29.5 to 10.705 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 8.21 | 2.82 | 29.5 | 19.93 | 8.754 | 2.719 | 1.407819 |
| 2 | 15.78 | 3.91 | 15.885 | 7.276 | 17.626 | 2.045 | 1.408102 |
| 3 | 23.63 | 5.02 | 10.705 | 2.497 | 26.029 | 1.811 | 1.408917 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 1.5 | 1.8043 / 40.9 | element 1 |
| 2 | 6.948 | 2.33 | air | asphere |
| 3 | 12.647 | 2.49 | 1.847 / 23.8 | element 2 |
| 4 | 46.07 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 10.21 | 3.5 | 1.5145 / 63.1 | element 3, asphere |
| 7 | -18.918 | 0.29 | air |  |
| 8 | 13.73 | 2.37 | 1.835 / 43 | element 4 |
| 9 | -7.102 | 0.6 | 1.6727 / 32.2 | element 5 |
| 10 | 5.521 | d10 | air |  |
| 11 | 22.163 | 2.55 | 1.5168 / 64.2 | element 6 |
| 12 | -40.6 | d12 | air |  |
| 13 | infinity | 3 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.708475 | -3.04314E-06 | 4.65971E-07 | -2.29706E-08 | 2.09566E-10 |
| 6 | -3.58538 | -2.52737E-05 | -5.45103E-06 | -2.15667E-07 | 4.32513E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.21 | mm | 0.0328 | printed | Eighth embodiment in text.md |
| f_2 | focal length | position 2 | 15.78 | mm | 0.0631 | printed | Eighth embodiment in text.md |
| f_3 | focal length | position 3 | 23.63 | mm | 0.0945 | printed | Eighth embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of the fifth lens (surface 9) is printed as 1.57270. With 1.67270,
  the value of the ninth and tenth embodiment for the same Abbe number 32.20, the printed focal
  lengths follow within 0.03 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
