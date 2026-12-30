# Zoom lens, 8 elements, 5.15 to 12.39 mm, f/2 to 2.8

- lens: US6104548A/embodiment-6
- source: US6104548A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.15 to 12.39
- f_number: 2 to 2.8
- half_field_deg: 30.2 to 13.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 8 elements and 1 aspheric
surface. The focal length is 5.15 to 12.39 mm at f/2 to 2.8, with a half field of 30.2 to 13.6
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2 | 30.2 | 2.89 | 10.66 | 5.92 | 1 | 5.027942 |
| 2 | 12.39 | 2.8 | 13.6 | 12.17 | 1.38 | 1.8 | 5.12 | 5.018695 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.506 | 1.6 | 1.51633 / 64.2 | element 1 |
| 2 | -171.365 | d2 | air |  |
| 3 | 14.53 | 1 | 1.804 / 46.6 | element 2 |
| 4 | 6.071 | 2.28 | air |  |
| 5 | -443.467 | 0.8 | 1.804 / 46.6 | element 3 |
| 6 | 9.031 | 0.88 | air |  |
| 7 | 8.921 | 2.1 | 1.68893 / 31.1 | element 4 |
| 8 | 59.057 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 7.139 | 2.3 | 1.804 / 46.6 | element 5, asphere |
| 11 | -42.369 | 0.15 | air |  |
| 12 | -93.663 | 2.87 | 1.84666 / 23.8 | element 6 |
| 13 | 6.292 | 0.72 | air |  |
| 14 | 18.851 | 2.1 | 1.804 / 46.6 | element 7 |
| 15 | -11 | d15 | air |  |
| 16 | infinity | 5 | 1.51633 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -3.828E-04 | -6.742E-07 | 1.339E-07 | -1.787E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.03 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 12.39 | mm | 0.03 | printed | Embodiment 6 in text.md |
| fg1 | focal length of lens unit 1, surfaces 1 to 2 |  | 81.42 | mm | 0.651 | printed | table of the conditions in text.md: |F_1|/F_W = 15.81 |
| fg2 | focal length of lens unit 2, surfaces 3 to 8 |  | -10.72 | mm | 0.0857 | printed | table of the conditions in text.md: |F_2|/F_W = 2.081 |
| fg3 | focal length of lens unit 3, surfaces 10 to 15 |  | 9.938 | mm | 0.0795 | printed | table of the conditions in text.md: |F_3|/F_W = 1.9297 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces are labeled d2, d8, d9 and d17 in the text, as in the other embodiments. Here
  the last one is d15.
- The table was read by an AI from the text of the patent and traced before it was taken.
