# Zoom lens, 8 elements, 5.15 to 12.12 mm, f/2 to 2.8

- lens: US6104548A/embodiment-5
- source: US6104548A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.15 to 12.12
- f_number: 2 to 2.8
- half_field_deg: 30.2 to 13.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 8 elements and 1 aspheric
surface. The focal length is 5.15 to 12.12 mm at f/2 to 2.8, with a half field of 30.2 to 13.9
degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2 | 30.2 | 3.18 | 11.56 | 5.92 | 1 | 2.283058 |
| 2 | 12.12 | 2.8 | 13.9 | 13.45 | 1.29 | 1.55 | 5.36 | 2.284159 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.483 | 1.6 | 1.51633 / 64.2 | element 1 |
| 2 | 279.352 | d2 | air |  |
| 3 | -202.847 | 1 | 1.804 / 46.6 | element 2, asphere |
| 4 | 6.116 | 2.09 | air |  |
| 5 | 9.395 | 1.9 | 1.6727 / 32.1 | element 3 |
| 6 | 28.2 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 26.334 | 1.6 | 1.83481 / 42.7 | element 4 |
| 9 | -26.636 | 0.15 | air |  |
| 10 | 6.569 | 2.3 | 1.713 / 53.8 | element 5 |
| 11 | 72.494 | 0.15 | air |  |
| 12 | -75.741 | 2.87 | 1.84666 / 23.8 | element 6 |
| 13 | 4.789 | 0.72 | air |  |
| 14 | 14.872 | 2.1 | 1.804 / 46.6 | element 7 |
| 15 | -17.513 | d15 | air |  |
| 16 | infinity | 5 | 1.51633 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.01E-04 | -6.716E-07 | -5.13E-10 | -1.396E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.03 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 12.12 | mm | 0.03 | printed | Embodiment 5 in text.md |
| fg1 | focal length of lens unit 1, surfaces 1 to 2 |  | 271.6 | mm | 2.17 | printed | table of the conditions in text.md: |F_1|/F_W = 52.73 |
| fg2 | focal length of lens unit 2, surfaces 3 to 6 |  | -13.26 | mm | 0.106 | printed | table of the conditions in text.md: |F_2|/F_W = 2.574 |
| fg3 | focal length of lens unit 3, surfaces 8 to 15 |  | 9.533 | mm | 0.0763 | printed | table of the conditions in text.md: |F_3|/F_W = 1.851 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces are labeled d2, d8, d9 and d17 in the text, as in the other embodiments. Here
  they are d2, d6, d7 and d15.
- The table was read by an AI from the text of the patent and traced before it was taken.
