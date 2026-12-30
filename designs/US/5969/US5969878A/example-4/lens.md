# Zoom lens, 9 elements, 5.2 to 14.98 mm, f/2.8 to 4.1

- lens: US5969878A/example-4
- source: US5969878A
- example: Example 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 14.98
- f_number: 2.8 to 4.1
- half_field_deg: 33 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 5.2 to 14.98 mm at f/2.8 to 4.1, with a half field of 33 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.8 | 33 | 17.14 | 0.96 | 1 | 5.123416 |
| 2 | 8.8 | not given | not given | 7.32 | 5.71 | 1.18 | 5.127677 |
| 3 | 14.98 | 4.1 | 12 | 1.6 | 14.49 | 1.08 | 5.124452 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.397 | 1.6 | 1.6968 / 55.46 | element 1 |
| 2 | 6.347 | 2.41 | air |  |
| 3 | -140.592 | 0.8 | 1.6968 / 55.46 | element 2 |
| 4 | 9.554 | 1.8 | air |  |
| 5 | 18.101 | 1.21 | 1.82027 / 29.7 | element 3, asphere |
| 6 | -340.398 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.954 | 1.5 | 1.6935 / 53.2 | element 4, asphere |
| 9 | 43.225 | 0.1 | air |  |
| 10 | 6.751 | 1.25 | 1.5168 / 64.2 | element 5 |
| 11 | 8.225 | 1.23 | air |  |
| 12 | 21.991 | 1.4 | 1.84666 / 23.78 | element 6 |
| 13 | 5.741 | 1.15 | air |  |
| 14 | -568.521 | 1.18 | 1.5168 / 64.2 | element 7 |
| 15 | -11.999 | 0.1 | air |  |
| 16 | 8.741 | 1.33 | 1.48749 / 70.44 | element 8 |
| 17 | 32.594 | d17 | air |  |
| 18 | 15.194 | 1.16 | 1.48749 / 70.44 | element 9 |
| 19 | 223.459 | d19 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 | plate |
| 21 | infinity | 1.1 | 1.54072 / 47.2 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 1.35582 | 1.88966E-04 | -6.89852E-06 | 5.65782E-07 | -1.40667E-08 |
| 8 | -0.6293 | -6.33333E-06 | 1.22896E-06 | -2.94688E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.0208 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.0352 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 14.98 | mm | 0.0599 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: K of surface 8 is printed as -0.0293 and taken as -0.6293. The rms radius of
  the light spot is then 0.005 mm or less at all positions, on the axis and in the field, instead of
  0.02 to 0.03. B (A6) of this surface stands as printed (1.22896 x 10^-6); an earlier version of
  this file had changed it.
- The table was read by an AI from the text of the patent and traced before it was taken.
