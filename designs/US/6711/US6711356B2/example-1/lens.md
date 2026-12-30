# Viewfinder, 6 elements, angular magnification 0.313 to 1.13

- lens: US6711356B2/example-1
- source: US6711356B2
- example: Example 1 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 31.2 to 8.4
- wavelength_um: 0.5461
- reading: AI

## Description

A viewfinder by Minolta Co., Ltd. from the patent "Real-image variable-magnification viewfinder". It
has 6 elements, 7 of the surfaces are aspheric. The angular magnification is 0.313 to 1.13. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.31335 | 31.2 | 0.512219 | 8.11896 | 0.3 |
| 2 | 1.13196 | 8.4 | 4.3509 | 0.4914 | 4.0889 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.5351 | 1.64494 | 1.49329 / 57.82 | element 1, asphere |
| 2 | -7.61151 | d2 | air | asphere |
| 3 | -4.73792 | 0.8 | 1.5785 / 33 | element 2, asphere |
| 4 | 7.13068 | d4 | air | asphere |
| 5 | 9.4264 | 2.41925 | 1.5277 / 52.1 | element 3, asphere |
| 6 | -5.38355 | d6 | air | asphere |
| 7 | infinity | 15.0161 | 1.5785 / 33 | element 4 |
| 8 | -14.0665 | 0.992397 | air |  |
| 9 | infinity | 1.8 | air |  |
| 10 | infinity | 21.8266 | 1.58779 / 30.48 | element 5 |
| 11 | infinity | 0.4 | air |  |
| 12 | 24.3347 | 1.7 | 1.49329 / 57.82 | element 6 |
| 13 | -12.5 | 11 | air | asphere |
| 14 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 97.6136 | 0 | 0 | 0 | 0 | 0 |
| 2 | -2.67774 | 4.1663E-04 | 2.1453E-06 | -1.9471E-07 | 6.7431E-08 | 0 |
| 3 | -3.37369 | 1.4335E-04 | -6.6388E-06 | 1.7666E-06 | 1.3881E-07 | 0 |
| 4 | -1.94118 | -4.0269E-04 | 5.1167E-06 | 9.3353E-07 | 0 | 0 |
| 5 | -0.650163 | -1.3146E-03 | 6.5408E-05 | 1.0424E-06 | 0 | 0 |
| 6 | -3.47553 | -1.6285E-03 | -4.888E-06 | 5.479E-06 | 0 | 0 |
| 13 | 0 | 1.8676E-05 | 1.3569E-05 | -6.0222E-07 | -9.139E-09 | 4.7424E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2W | lateral magnification of the second lens unit | position 1 | -0.621 |  | 0.02 | printed | table 7 in text.md |
| m_3W | lateral magnification of the third lens unit | position 1 | -0.666 |  | 0.02 | printed | table 7 in text.md |
| m_2T | lateral magnification of the second lens unit | position 2 | -1.228 |  | 0.045 | printed | table 7 in text.md |
| m_3T | lateral magnification of the third lens unit | position 2 | -1.214 |  | 0.06 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Index at the e line, 546.1 nm.
- The printed magnifications of the lens units follow within 2 %, and better if the first lens has
  the index 1.4913 of the d line instead of 1.49329; so they seem to be calculated for another
  color.
- The image lies in the stated frame inside the prisms, which are drawn unfolded.
- With the printed numbers the light leaves with -0.93, -0.5 dioptres for a distant object.
- The patent prints .epsilon. = 1 + K. The table has K.
- The table was read by an AI from the text of the patent and traced before it was taken.
