# Zoom lens, 7 elements, 5.76 to 16.13 mm, f/2.9 to 4.8

- lens: US6943960B2/embodiment-3
- source: US6943960B2
- example: Embodiment 3 (tables 11 to 14) in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.76 to 16.13
- f_number: 2.9 to 4.8
- half_field_deg: 31.1 to 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens including at least one
aspheric lens surface". It has 7 elements and 4 aspheric surfaces. The focal length is 5.76 to 16.13
mm at f/2.9 to 4.8, with a half field of 31.1 to 11.6 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.76 | 2.9 | 31.1 | 21.74 | 7.93 | 0.007944561 |
| 2 | 16.13 | 4.8 | 11.6 | 3.36 | 18.81 | 0.01174183 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -77.8625 | 1.2 | 1.50869 / 56 | element 1, asphere |
| 2 | 4.6904 | 4.19 | air | asphere |
| 3 | 9.3491 | 2.3 | 1.76182 / 26.5 | element 2 |
| 4 | 13.183 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 6.7143 | 2.95 | 1.50869 / 56 | element 3, asphere |
| 7 | -19.4875 | 1.25 | air | asphere |
| 8 | -187.998 | 1.04 | 1.834 / 37.2 | element 4 |
| 9 | 4.933 | 3.59 | 1.51633 / 64.1 | element 5 |
| 10 | -10.0411 | 3.47 | air |  |
| 11 | -12.3476 | 1.03 | 1.50869 / 56 | element 6 |
| 12 | -15.3094 | d12 | air |  |
| 13 | infinity | 1.75 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 23.07997 | 6.964052E-04 | 8.066175E-05 | 1.501386E-06 | -5.010894E-06 | 3.34934E-07 | 4.924292E-08 | -7.307155E-09 | 3.668512E-10 |
| 2 | -1.31638 | 6.740893E-04 | 9.55421E-04 | -1.50188E-05 | 5.185462E-07 | 1.819851E-06 | -6.694942E-07 | 1.659582E-08 | 8.524903E-09 |
| 6 | -0.623329 | 0 | -6.80861E-05 | 0 | -5.381899E-06 | 0 | -4.454396E-07 | 0 | -1.976232E-08 |
| 7 | -27.0101 | 0 | -2.52128E-04 | 0 | 4.946846E-06 | 0 | -1.619543E-06 | 0 | 2.549204E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.76 | mm | 0.023 | printed | Embodiment 3 (tables 11 to 14) in text.md |
| f_2 | focal length | position 2 | 16.13 | mm | 0.0645 | printed | Embodiment 3 (tables 11 to 14) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 + K. The table below has K. Real rays show it: with the printed numbers as K
  the lens would not be sharp.
- The back of the last plate is the image plane, within 0.02 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
