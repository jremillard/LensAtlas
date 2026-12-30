# Zoom lens, embodiment 3

- lens: US5771123A/embodiment-3
- source: US5771123A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.95
- f_number: 1.66 to 3.7
- half_field_deg: 31.1 to 1.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having image stabilizing function".
It has 17 elements and 3 aspheric surfaces. The focal length is 1 to 19.95 mm at f/1.66 to 3.7, with
a half field of 31.1 to 1.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d22 | d25 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 31.1 | 0.23 | 6.88 | 0.62 | 2.52 | 1.041524 |
| 2 | 7.33 | not given | not given | 5.37 | 1.74 | 2.49 | 0.65 | 1.046627 |
| 3 | 19.95 | 3.7 | 1.75 | 6.82 | 0.3 | 0.62 | 2.52 | 0.9991411 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.042 | 0.32 | 1.846659 / 23.8 | element 1 |
| 2 | 7.804 | 0.05 | air |  |
| 3 | 8.213 | 1.05 | 1.603112 / 60.7 | element 2 |
| 4 | -47.054 | 0.04 | air |  |
| 5 | 6.163 | 0.79 | 1.603112 / 60.7 | element 3 |
| 6 | 20.829 | d6 | air |  |
| 7 | 11.83 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.644 | 0.59 | air |  |
| 9 | -2.54 | 0.15 | 1.772499 / 49.6 | element 5 |
| 10 | 3.782 | 0.21 | air |  |
| 11 | 4.262 | 0.44 | 1.846659 / 23.8 | element 6 |
| 12 | -9.296 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 23.655 | 0.62 | 1.6691 / 55.4 | element 7 |
| 15 | -5.538 | 0.25 | air | asphere |
| 16 | infinity | 0.2 | 1.523 / 58.6 | element 8 |
| 17 | infinity | 0.74 | 1.4165 / 52.2 | element 9 |
| 18 | infinity | 0.2 | 1.523 / 58.6 | element 10 |
| 19 | infinity | 0.69 | air |  |
| 20 | 8.022 | 0.89 | 1.693501 / 53.2 | element 11 |
| 21 | -2.408 | 0.17 | 1.846659 / 23.8 | element 12 |
| 22 | -5.664 | d22 | air |  |
| 23 | -3.002 | 0.49 | 1.846659 / 23.8 | element 13 |
| 24 | -2.174 | 0.17 | 1.583126 / 59.4 | element 14 |
| 25 | 6.656 | d25 | air | asphere |
| 26 | -9.673 | 0.54 | 1.583126 / 59.4 | element 15 |
| 27 | -2.719 | 0.05 | air | asphere |
| 28 | 2.483 | 0.15 | 1.846659 / 23.8 | element 16 |
| 29 | 1.518 | 1.01 | 1.622992 / 58.1 | element 17 |
| 30 | 6.158 | 0.49 | air |  |
| 31 | infinity | 0.91 | 1.51633 / 64.2 | glass block |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.954257 | 3.08868E-04 | 4.12657E-05 | -2.62894E-05 | 0 |
| 25 | -8.04143 | 1.28861E-03 | -8.89181E-04 | 0 | 0 |
| 27 | -0.0213 | 4.90698E-03 | 7.38385E-04 | 7.14546E-05 | -3.33997E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 7.33 | mm | 0.0293 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 19.95 | mm | 0.0798 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end. The three plane plates behind the
  stop are the variable-angle prism that steadies the picture; it is drawn with parallel faces.
- The far focal length comes out 1.5 percent longer than printed; the image stays in one plane at
  all positions, so this is taken as rounding of the two-digit spaces. At the wide-angle end the
  light on the axis is not as sharp as in the other examples (0.07); the sign of one aspheric term
  may be wrong, perhaps B of R25.
- The table was read by an AI from the text of the patent and traced before it was taken.
