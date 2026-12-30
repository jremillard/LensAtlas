# Zoom lens, 7 elements, 21.7 to 61.3 mm, f/5.1 to 7.1

- lens: US6038083A/embodiment-2
- source: US6038083A
- example: Tables 3 and 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.7 to 61.3
- f_number: 5.1 to 7.1
- half_field_deg: 38.2 to 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Compact zoom lens". It has 7 elements
and 6 aspheric surfaces. The focal length is 21.7 to 61.3 mm at f/5.1 to 7.1, with a half field of
38.2 to 15.6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 |
|---|---|---|---|---|---|---|
| 1 | 21.7 | 5.1 | 38.2 | 4.67 | 7.19 | 4.14415 |
| 2 | 61.3 | 7.1 | 15.6 | 3.44 | 0.88 | 38.12153 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.765 | 1.47 | 1.84665 / 23.9 | element 1 |
| 2 | -17.013 | 0.1 | air |  |
| 3 | 27.47 | 2.37 | 1.60222 / 41.3 | element 2, asphere |
| 4 | 87.421 | d4 | air | asphere |
| 5 | 29.52 | 1.79 | 1.74186 / 87.1 | element 3 |
| 6 | 77.793 | 0.1 | air |  |
| 7 | 25.48 | 2.59 | 1.49577 / 81.6 | element 4 |
| 8 | -16.354 | d8 | air | asphere |
| 9 | -14.468 | 1.45 | 1.49023 / 57.5 | element 5, asphere |
| 10 | -22.12 | 0.1 | air | asphere |
| 11 | -265.009 | 1.6 | 1.80518 / 25.5 | element 6 |
| 12 | -41.395 | 3.34 | air |  |
| 13 | -8.833 | 1.07 | 1.8155 / 44.4 | element 7, asphere |
| 14 | -59.695 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.41034 | -5.51482E-05 | 1.91063E-06 | 1.68526E-08 | -1.19361E-10 |
| 4 | 0.39966 | -3.89777E-05 | 2.82415E-06 | 2.17639E-09 | 9.10041E-10 |
| 8 | 3.86023 | 1.81501E-04 | 3.44959E-06 | -5.71433E-08 | -9.89506E-11 |
| 9 | 2.63039 | 6.80936E-04 | -5.65432E-07 | -4.2517E-08 | 1.3441E-09 |
| 10 | 7.30717 | 4.92557E-04 | -3.06237E-06 | -1.20873E-08 | 7.5423E-10 |
| 13 | -0.21906 | 4.43607E-05 | -2.45463E-06 | 3.25195E-08 | -5.34292E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.7 | mm | 0.0868 | printed | Tables 3 and 4 in text.md |
| f_2 | focal length | position 2 | 61.3 | mm | 0.245 | printed | Tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the glass of surface 9 is printed as 1.49700 with the Abbe number 57.5. It is taken
  as 1.49023, as the other two embodiments print it for this Abbe number; with it both focal lengths
  follow within 0.1 % (1.4 % off with the printed one).
- **Doubtful:** at the long end the outermost rays from the axis meet 3.7 mm in front of the focus
  of the inner ones, seven times worse than in the other two embodiments. A digit of the aspheric
  terms or the unusual glass 1.74186 / 87.1 of surface 5 is probably misprinted. No single change is
  clearly right, so these numbers are kept as printed.
- The patent says that the diaphragm lies between the first and the second lens group (surfaces 4
  and 5). It does not print the place.
- The patent's formula has 1 - k in place of 1 + K, so K here is k - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
