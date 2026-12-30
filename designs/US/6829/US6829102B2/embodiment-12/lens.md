# Zoom lens, 9 elements, 5.98 to 16.89 mm, f/2.82 to 4.82

- lens: US6829102B2/embodiment-12
- source: US6829102B2
- example: Embodiment 12 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.98 to 16.89
- f_number: 2.82 to 4.82
- half_field_deg: 39.16 to 15.52
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, and camera and portable information
terminal for utilizing zoom lens". It has 9 elements and 4 aspheric surfaces. The focal length is
5.98 to 16.89 mm at f/2.82 to 4.82, with a half field of 39.16 to 15.52 degrees. The table gives 3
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
| 1 | 5.98 | 2.82 | 39.16 | 18.67 | 4.39 | 3.741 | 0.9996463 |
| 2 | 10.05 | not given | not given | 8.19 | 10.26 | 3.094 | 0.9999133 |
| 3 | 16.89 | 4.82 | 15.52 | 1.5 | 18.59 | 3.12 | 0.9998862 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.661 | 1.2 | 1.8042 / 46.5 | element 1 |
| 2 | 9.772 | 1.42 | air |  |
| 3 | 18.132 | 1.2 | 1.8061 / 40.74 | element 2 |
| 4 | 7.275 | 2.98 | air | asphere |
| 5 | 15.576 | 2.55 | 1.76182 / 26.61 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 9.421 | 1.76 | 1.8061 / 40.73 | element 4, asphere |
| 9 | 30.094 | 0.66 | air |  |
| 10 | 7.615 | 1.26 | 1.84666 / 23.78 | element 5 |
| 11 | 4.733 | 2.6 | 1.48749 / 70.44 | element 6 |
| 12 | 14.515 | 0.8 | 1.76182 / 26.61 | element 7 |
| 13 | 6.136 | 0.47 | air |  |
| 14 | 15.688 | 1.62 | 1.5168 / 64.2 | element 8 |
| 15 | -26.089 | d15 | air | asphere |
| 16 | 17.208 | 1.95 | 1.58913 / 61.25 | element 9, asphere |
| 17 | 639.864 | d17 | air |  |
| 18 | infinity | 1.98 | 1.5168 / 64.2 | filter or cover plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.51459E-04 | -8.1358E-06 | 4.08027E-07 | -2.24087E-08 | 4.71948E-10 | -8.86171E-13 | -1.42043E-13 | 1.59011E-15 |
| 8 | 0 | -7.63659E-05 | 6.37036E-07 | -1.16821E-07 | 3.7407E-09 | 0 | 0 | 0 | 0 |
| 15 | 0 | 1.00867E-04 | 2.91679E-07 | -3.63439E-07 | 9.13541E-09 | 0 | 0 | 0 | 0 |
| 16 | 0 | -3.89759E-05 | 5.94128E-06 | -2.5975E-07 | 4.43344E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.98 | mm | 0.0239 | printed | Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 16.89 | mm | 0.0676 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the text prints A8 of surface 15 with a plus sign. With -3.63439E-7 the light meets in
  one point.
- The text lists A16 of surface 4 twice; the second one is A18, as in the other embodiments.
- A10 of surface 4: the patent prints the exponent as "10-^8".
- The table was read by an AI from the text of the patent and traced before it was taken.
