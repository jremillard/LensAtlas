# Zoom lens, 11 elements, 3.69 to 34.83 mm, f/1.85 to 2.66

- lens: US6754009B2/embodiment-3
- source: US6754009B2
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 34.83
- f_number: 1.85 to 2.66
- half_field_deg: 26 to 2.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image taking apparatus having
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 3.69 to 34.83 mm at
f/1.85 to 2.66, with a half field of 26 to 2.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.69 | 1.85 | 26 | 0.67 | 9.48 | 4.2 | 2 | 2.032673 |
| 2 | 11.35 | not given | not given | 5.68 | 4.48 | 1.52 | 4.68 | 2.022635 |
| 3 | 34.83 | 2.66 | 2.95 | 8.74 | 1.41 | 4.55 | 1.65 | 2.053621 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.915 | 0.65 | 1.805181 / 25.4 | element 1 |
| 2 | 12.598 | 3.87 | 1.603112 / 60.6 | element 2 |
| 3 | -88.788 | 0.12 | air |  |
| 4 | 11.051 | 2.61 | 1.696797 / 55.5 | element 3 |
| 5 | 34.127 | d5 | air |  |
| 6 | 24.778 | 0.5 | 1.772499 / 49.6 | element 4 |
| 7 | 3.451 | 1.8 | air |  |
| 8 | -4.837 | 0.58 | 1.66532 / 55.4 | element 5, asphere |
| 9 | 4.193 | 1.79 | 1.805181 / 25.4 | element 6 |
| 10 | 149.426 | d10 | air |  |
| 11 | infinity | 0.8 | air | stop |
| 12 | 6.008 | 2.87 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -9.664 | 0.12 | air | asphere |
| 14 | 12.74 | 1.4 | 1.712995 / 53.9 | element 8 |
| 15 | 392.839 | 0.5 | 1.84666 / 23.8 | element 9 |
| 16 | 6.058 | d16 | air |  |
| 17 | 9.471 | 1.71 | 1.51633 / 64.1 | element 10, asphere |
| 18 | -16.47 | d18 | air |  |
| 19 | infinity | 2.96 | 1.51633 / 64.1 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -4.93661 | -5.26492E-03 | 9.96493E-05 | 3.82E-05 | -1.02467E-05 | 3.52663E-07 |
| 12 | -3.64162 | 8.46158E-04 | -1.57792E-05 | -4.10179E-07 | -3.86072E-08 | 0 |
| 13 | -2.82647 | -8.13232E-05 | 2.83364E-05 | -2.92979E-06 | 4.39152E-08 | 0 |
| 17 | -0.592187 | -1.14341E-04 | -2.76062E-05 | -2.91028E-06 | 7.55644E-07 | -4.93722E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 11.35 | mm | 0.0454 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 34.83 | mm | 0.139 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- k of surface 13 is printed as +2.82647 and was read as negative: only then do the rays of the full
  aperture and of the field meet, at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
