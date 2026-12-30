# Zoom lens, 8 elements, 5.38 to 10.79 mm, f/2.6 to 4

- lens: US6735020B2/example-1
- source: US6735020B2
- example: Numeric Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.38 to 10.79
- f_number: 2.6 to 4
- half_field_deg: 31.3 to 16.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
8 elements and 3 aspheric surfaces. The focal length is 5.38 to 10.79 mm at f/2.6 to 4, with a half
field of 31.3 to 16.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.38 | 2.6 | 31.3 | 7.66 | 1.9 | 3.98 | 1.010369 |
| 2 | 7.64 | not given | not given | 4.7 | 7.53 | 2.7 | 1.016545 |
| 3 | 10.79 | 4 | 16.9 | 2.07 | 12.77 | 1.82 | 1.015971 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.243 | 1.2 | 1.8061 / 40.7 | element 1 |
| 2 | 3.571 | 1.1 | air | asphere |
| 3 | 6.713 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 30.266 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 3.324 | 1.8 | 1.49171 / 57.4 | element 3, asphere |
| 7 | 12.692 | 0.5 | 1.58306 / 30.2 | element 4 |
| 8 | 3.419 | 0.68 | air |  |
| 9 | 21.534 | 0.6 | 1.58306 / 30.2 | element 5 |
| 10 | 6.695 | 1.6 | 1.6968 / 55.5 | element 6 |
| 11 | -12.444 | d11 | air |  |
| 12 | 9.015 | 1.5 | 1.49171 / 57.4 | element 7, asphere |
| 13 | 800.264 | d13 | air |  |
| 14 | infinity | 2.8 | 1.51633 / 64.1 | element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.00599 | 6.78632E-04 | 1.10721E-05 | -1.48659E-06 | 1.82326E-07 | -7.74158E-09 |
| 6 | -1.08624 | 2.10302E-03 | 4.97777E-05 | 3.10005E-06 | 0 | 0 |
| 12 | 0 | -5.19269E-04 | 9.18414E-05 | -7.03831E-06 | 2.06886E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.38 | mm | 0.0215 | printed | Numeric Example 1 in text.md |
| f_2 | focal length | position 2 | 7.64 | mm | 0.0306 | printed | Numeric Example 1 in text.md |
| f_3 | focal length | position 3 | 10.79 | mm | 0.0432 | printed | Numeric Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
