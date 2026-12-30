# Zoom lens, 16 elements, 28.9 to 193.24 mm, f/3.6 to 5.75

- lens: US6147810A/example-7
- source: US6147810A
- example: Example 7 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 193.24
- f_number: 3.6 to 5.75
- half_field_deg: 36.8 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having focusing subunit in second
lens unit and optical apparatus equipped with the same". It has 16 elements and 2 aspheric surfaces.
The focal length is 28.9 to 193.24 mm at f/3.6 to 5.75, with a half field of 36.8 to 6.4 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d13 | d14 | d18 | d21 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.6 | 36.8 | 1 | 7.97 | 11.39 | 11.24 | 0.8 | 1.8 | 11.46 | 44.0655 |
| 2 | 67.79 | not given | not given | 18.64 | 10.57 | 10.27 | 1.38 | 2.27 | 6.06 | 5.73 | 63.32842 |
| 3 | 193.24 | 5.75 | 6.4 | 42.21 | 15.25 | 1.13 | 1.49 | 2.42 | 9.55 | 2.09 | 72.62388 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.462 | 1.5 | 1.846658 / 23.9 | element 1 |
| 2 | 65.858 | 9.62 | 1.56907 / 71.3 | element 2 |
| 3 | 3801.583 | 0.2 | air |  |
| 4 | 57.45 | 6.76 | 1.712995 / 53.9 | element 3 |
| 5 | 153.053 | d5 | air |  |
| 6 | 98.252 | 1.7 | 1.696797 / 55.5 | element 4, asphere |
| 7 | 20.065 | d7 | air |  |
| 8 | -53.136 | 1.1 | 1.882997 / 40.8 | element 5 |
| 9 | 23.56 | 0.52 | air |  |
| 10 | 24.222 | 4.12 | 1.84666 / 23.8 | element 6 |
| 11 | -48.645 | 0.4 | air |  |
| 12 | -35.185 | 1 | 1.882997 / 40.8 | element 7 |
| 13 | 278.283 | d13 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 0.39 | air | stop |
| 16 | 29.436 | 1 | 1.84666 / 23.8 | element 8 |
| 17 | 16.511 | 5.42 | 1.696797 / 55.5 | element 9 |
| 18 | -45.131 | d18 | air |  |
| 19 | 27.883 | 4.52 | 1.48749 / 70.2 | element 10 |
| 20 | -25.709 | 1 | 1.882997 / 40.8 | element 11 |
| 21 | 368.478 | d21 | air |  |
| 22 | -33.741 | 2.25 | 1.84666 / 23.8 | element 12 |
| 23 | -14.714 | 1 | 1.712995 / 53.9 | element 13 |
| 24 | 97.111 | d24 | air |  |
| 25 | 62.233 | 6.63 | 1.563839 / 60.7 | element 14 |
| 26 | -25.157 | 0.2 | air |  |
| 27 | -1590.68 | 2.76 | 1.48749 / 70.2 | element 15 |
| 28 | -44.31 | 3.13 | air | asphere |
| 29 | -21.158 | 1.4 | 1.846658 / 23.9 | element 16 |
| 30 | -50.05 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.78935E-06 | -4.14745E-09 | 8.35869E-12 | 3.40595E-15 |
| 28 | 0 | 7.15437E-06 | -1.89273E-11 | 8.90354E-11 | -2.7057E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 67.79 | mm | 0.271 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 193.24 | mm | 0.773 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is a movable flare cutter.
- The table was read by an AI from the text of the patent and traced before it was taken.
