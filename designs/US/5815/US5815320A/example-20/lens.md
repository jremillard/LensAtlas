# Zoom lens, 9 elements, 39.45 to 111.68 mm, f/3.97 to 8.44

- lens: US5815320A/example-20
- source: US5815320A
- example: Example 20 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.45 to 111.68
- f_number: 3.97 to 8.44
- half_field_deg: 28.85 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 1 aspheric
surface. The focal length is 39.45 to 111.68 mm at f/3.97 to 8.44, with a half field of 28.85 to 11
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 39.45 | 3.97 | 28.85 | 2.8 | 3.49 | 15.98 | 6.086978 |
| 2 | 67.07 | not given | not given | 13.31 | 2.7 | 7.2 | 26.2071 |
| 3 | 111.68 | 8.44 | 11 | 24.53 | 1.24 | 1.09 | 54.15872 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.422 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 25.593 | 0.7 | air |  |
| 3 | 22.503 | 2.4 | 1.48749 / 70.2 | element 2 |
| 4 | 98.172 | d4 | air |  |
| 5 | infinity | 2.68 | air | stop |
| 6 | -12.34 | 2.8 | 1.51742 / 52.4 | element 3 |
| 7 | -43.74 | 3.35 | 1.72825 / 28.5 | element 4 |
| 8 | -17.421 | d8 | air |  |
| 9 | 31.996 | 1.1 | 1.84666 / 23.8 | element 5 |
| 10 | 14.811 | 4 | 1.58313 / 59.4 | element 6 |
| 11 | -38.589 | d11 | air | asphere |
| 12 | -28.321 | 2.5 | 1.84666 / 23.8 | element 7 |
| 13 | -19.532 | 0.15 | air |  |
| 14 | -29.987 | 1.4 | 1.713 / 53.8 | element 8 |
| 15 | -121.199 | 4.09 | air |  |
| 16 | -20.813 | 1.7 | 1.7432 / 49.3 | element 9 |
| 17 | -134.922 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.758857 | 8.3999E-07 | 7.94711E-08 | -2.28707E-09 | 1.23435E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.45 | mm | 0.158 | printed | Example 20 in text.md |
| f_2 | focal length | position 2 | 67.07 | mm | 0.268 | printed | Example 20 in text.md |
| f_3 | focal length | position 3 | 111.68 | mm | 0.447 | printed | Example 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading (39.33 to 111.52, F-number, field) is that of example 19. The F-numbers and the field
  are taken from it, as nothing else is printed; the focal lengths are nearly the same.
- Example 13 of the patent is the same lens (with two misprints: d13 = 0.45 and an Abbe number
  22.8).
- The table was read by an AI from the text of the patent and traced before it was taken.
