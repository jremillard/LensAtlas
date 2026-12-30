# Zoom lens, 7 elements, 5.9 to 17.06 mm, f/2.79 to 4.81

- lens: US6710934B2/embodiment-2
- source: US6710934B2
- example: Second embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 17.06
- f_number: 2.79 to 4.81
- half_field_deg: 30.345 to 10.855
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 5.9 to 17.06 mm at f/2.79 to 4.81, with a half
field of 30.345 to 10.855 degrees. The table gives 3 positions.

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
| 1 | 5.9 | 2.79 | 30.345 | 16.375 | 5.535 | 2.584 | 1.707891 |
| 2 | 11.76 | 3.78 | 15.665 | 5.429 | 11.342 | 3.269 | 1.707295 |
| 3 | 17.06 | 4.81 | 10.855 | 2.471 | 17.988 | 2.632 | 1.702983 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.836 | 1.3 | 1.751 / 45.4 | element 1 |
| 2 | 5.192 | 1.9 | air | asphere |
| 3 | 8.969 | 1.9 | 1.847 / 23.8 | element 2 |
| 4 | 19.527 | d4 | air |  |
| 5 | infinity | 0.65 | air | stop |
| 6 | 8.908 | 2.72 | 1.515 / 63.1 | element 3, asphere |
| 7 | -13.185 | 0.13 | air |  |
| 8 | 12.139 | 1.97 | 1.804 / 46.5 | element 4 |
| 9 | -5.374 | 0.6 | 1.648 / 33.8 | element 5 |
| 10 | 4.841 | d10 | air |  |
| 11 | 46.665 | 1.63 | 1.515 / 63.1 | element 6, asphere |
| 12 | -18.405 | d12 | air |  |
| 13 | infinity | 2.35 | 1.517 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.524595 | -4.27005E-05 | 4.98214E-06 | -1.27066E-07 | -3.65007E-10 |
| 6 | -3.918027 | -2.2715E-04 | -2.05677E-05 | -6.76607E-08 | -3.48492E-08 |
| 11 | -683.25972 | 5.11578E-04 | -5.51033E-05 | 2.85737E-06 | -6.07086E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.0236 | printed | Second embodiment in text.md |
| f_2 | focal length | position 2 | 11.76 | mm | 0.047 | printed | Second embodiment in text.md |
| f_3 | focal length | position 3 | 17.06 | mm | 0.0682 | printed | Second embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls the last asphere surface 11; in the other embodiments it is surface 12. Used as
  printed; the rays agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
