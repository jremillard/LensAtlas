# Zoom lens, 7 elements, 5.91 to 17.06 mm, f/2.8 to 4.84

- lens: US6710934B2/embodiment-4
- source: US6710934B2
- example: Fourth embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.91 to 17.06
- f_number: 2.8 to 4.84
- half_field_deg: 30.295 to 10.94
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 5.91 to 17.06 mm at f/2.8 to 4.84, with a half
field of 30.295 to 10.94 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.91 | 2.8 | 30.295 | 16.61 | 4.974 | 2.675 | 1.706369 |
| 2 | 11.75 | 3.85 | 15.745 | 5.8 | 11.509 | 2.784 | 1.702197 |
| 3 | 17.06 | 4.84 | 10.94 | 2.5 | 17.6734 | 2.675 | 1.696432 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.976 | 1.3 | 1.806 / 40.7 | element 1 |
| 2 | 5.26 | 1.53 | air | asphere |
| 3 | 8.493 | 2.08 | 1.847 / 23.8 | element 2 |
| 4 | 22.756 | d4 | air |  |
| 5 | infinity | 0.65 | air | stop |
| 6 | 8.232 | 2.63 | 1.515 / 63.1 | element 3, asphere |
| 7 | -12.408 | 0.14 | air | asphere |
| 8 | 12.68 | 1.91 | 1.804 / 46.5 | element 4 |
| 9 | -5.543 | 0.6 | 1.648 / 33.8 | element 5 |
| 10 | 4.56 | d10 | air |  |
| 11 | 50.1 | 1.77 | 1.515 / 63.1 | element 6 |
| 12 | -14.253 | d12 | air | asphere |
| 13 | infinity | 2.35 | 1.517 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.559111 | -1.66786E-05 | -3.51578E-07 | -3.18581E-08 | -7.83358E-10 |
| 6 | -3.569515 | -2.40665E-04 | -3.60723E-05 | -1.31973E-06 | 3.28949E-08 |
| 7 | 0.617655 | -3.91816E-05 | -1.18013E-05 | -1.7914E-06 | 1.10012E-07 |
| 12 | -23.070513 | -7.67529E-04 | 2.83532E-05 | -5.00196E-07 | -2.80553E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.91 | mm | 0.0236 | printed | Fourth embodiment in text.md |
| f_2 | focal length | position 2 | 11.75 | mm | 0.047 | printed | Fourth embodiment in text.md |
| f_3 | focal length | position 3 | 17.06 | mm | 0.0682 | printed | Fourth embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lost exponent: A4 of surface 7 is printed as "-0.391816E". It is read as -0.391816E-04, with which
  the light focuses well at all three positions, as in embodiment 6 (-0.780982E-04).
- The table was read by an AI from the text of the patent and traced before it was taken.
