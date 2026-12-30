# Wide-angle zoom lens for a compact camera, 7 elements, 29 to 83.2 mm, f/5.7 to 10.6

- lens: US6510009B2/embodiment-7
- source: US6510009B2
- example: Numerical data 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 83.2
- f_number: 5.7 to 10.6
- half_field_deg: 37.5 to 14.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a compact 35 mm film camera, with a positive group in front and a
negative one behind. 7 elements, 1 aspheric surface. The first element is hollow on both sides,
which gives a field of more than 70 degrees.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 29 | 5.7 | 37.5 | 12.91281 | 6.6402 |
| 2 | 48 | 8.3 | 24.8 | 6.28188 | 27.3654 |
| 3 | 83.2 | 10.6 | 14.7 | 2.01974 | 65.6456 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.1295 | 3.3221 | 1.80440 / 39.59 | element 1 |
| 2 | 92.5269 | 0.3838 | air |  |
| 3 | 139.1984 | 2.3 | 1.52542 / 55.78 | element 2 |
| 4 | -269.2381 | 0.7424 | air | asphere |
| 5 | 64.5219 | 2.2918 | 1.48749 / 70.23 | element 3 |
| 6 | -25.9828 | 1.0228 | air |  |
| 7 | 29.1531 | 5.3882 | 1.51633 / 64.14 | element 4 |
| 8 | -16.1758 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 498.4803 | 1.3 | 1.71999 / 50.22 | element 5 |
| 11 | 33.0024 | 0.5 | air |  |
| 12 | 58.386 | 3.0384 | 1.51742 / 52.43 | element 6 |
| 13 | -43.6164 | 4.7739 | air |  |
| 14 | -13.7242 | 1.8 | 1.71999 / 50.22 | element 7 |
| 15 | -82.1496 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 9.7729E-05 | -4.1226E-08 | 1.0008E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Numerical data 7 in text.md |
| f_2 | focal length | position 2 | 48 | mm | 0.192 | printed | lens table of Numerical data 7 in text.md |
| f_3 | focal length | position 3 | 83.2 | mm | 0.3328 | printed | lens table of Numerical data 7 in text.md |
| bf_2 | back focal distance | position 2 | 27.36545 | mm | 0.027 | printed | lens table of Numerical data 7 in text.md |
| bf_3 | back focal distance | position 3 | 65.64564 | mm | 0.066 | printed | lens table of Numerical data 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 9.7729 x 10^-4 for A4 of surface 4. It is 9.7729 x 10^-5: with it the light
  spots over the whole picture shrink from between 1.5 and 17 mm to between 0.05 and 0.15 mm at all
  three positions.
- The patent prints 6.28188 mm for the image distance at the first position. The other two positions
  agree to four digits, but here the light comes together at 6.640 mm, with a focal length of 28.95
  mm (printed 29.0). The printed 6.28188 is the number of d9 at the second position, so it was
  printed twice by mistake. The last thickness of this position is the calculated one.
- The table was read by an AI from the text of the patent and traced before it was taken.
