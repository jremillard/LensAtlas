# Zoom lens, 12 elements, 4.86 to 46.73 mm, f/1.85 to 2.43

- lens: US7133214B2/example-1
- source: US7133214B2
- example: Numerical example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.86 to 46.73
- f_number: 1.85 to 2.43
- half_field_deg: 28.7 to 3.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image-taking apparatus
having the same". It has 12 elements and 1 aspheric surface. The focal length is 4.86 to 46.73 mm at
f/1.85 to 2.43, with a half field of 28.7 to 3.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.86 | 1.85 | 28.7 | 0.6 | 15.77 | 4.21 | 4.65 | 2.125793 |
| 2 | 11.43 | not given | not given | 8.16 | 8.21 | 1.9 | 6.95 | 2.134901 |
| 3 | 46.73 | 2.43 | 3.25 | 15.72 | 0.65 | 5.54 | 3.31 | 2.138602 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.439 | 1.05 | 1.84666 / 23.9 | element 1 |
| 2 | 21.972 | 4.42 | 1.60311 / 60.6 | element 2 |
| 3 | -175.91 | 0.17 | air |  |
| 4 | 18.527 | 2.68 | 1.7725 / 49.6 | element 3 |
| 5 | 49.994 | d5 | air |  |
| 6 | 40.31 | 0.6 | 1.84666 / 23.9 | element 4 |
| 7 | 6.119 | 2 | air |  |
| 8 | -15.571 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 15.571 | 1.7 | air |  |
| 10 | 14.649 | 2.27 | 1.84666 / 23.9 | element 6 |
| 11 | -11.573 | 0.07 | air |  |
| 12 | -10.432 | 0.6 | 1.7725 / 49.6 | element 7 |
| 13 | 49.276 | d13 | air |  |
| 14 | 9.009 | 2.13 | 1.6935 / 53.2 | element 8, asphere |
| 15 | 146.263 | 1.25 | air |  |
| 16 | infinity | 2.62 | air | stop |
| 17 | 17.86 | 0.6 | 1.84666 / 23.9 | element 9 |
| 18 | 7.66 | 0.45 | air |  |
| 19 | 14.925 | 1.34 | 1.60311 / 60.6 | element 10 |
| 20 | -247.566 | d20 | air |  |
| 21 | 11.668 | 2.74 | 1.713 / 53.9 | element 11 |
| 22 | -9.023 | 0.5 | 1.84666 / 23.9 | element 12 |
| 23 | -46.321 | d23 | air |  |
| 24 | infinity | 2.4 | 1.51633 / 64.1 | plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.18605 | -1.1849E-04 | -6.4358E-07 | 6.5716E-11 | -1.3436E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.86 | mm | 0.0194 | printed | Numerical example 1 in text.md |
| f_2 | focal length | position 2 | 11.43 | mm | 0.0457 | printed | Numerical example 1 in text.md |
| f_3 | focal length | position 3 | 46.73 | mm | 0.187 | printed | Numerical example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
