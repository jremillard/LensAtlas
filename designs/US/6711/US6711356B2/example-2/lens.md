# Viewfinder, 9 elements, angular magnification 0.312 to 1.49

- lens: US6711356B2/example-2
- source: US6711356B2
- example: Example 2 in text.md
- type: viewfinder
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 30.5 to 6.3
- wavelength_um: 0.5461
- reading: AI

## Description

A viewfinder by Minolta Co., Ltd. from the patent "Real-image variable-magnification viewfinder". It
has 9 elements, 8 of the surfaces are aspheric. The angular magnification is 0.312 to 1.49. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.31188 | 30.5 | 0.404295 | 7.92638 | 0.3 |
| 2 | 1.48919 | 6.3 | 4.2334 | 0.4361 | 3.9612 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.4722 | 1.4904 | 1.49329 / 57.82 | element 1, asphere |
| 2 | -6.06833 | d2 | air | asphere |
| 3 | -4.89479 | 0.8 | 1.5785 / 33 | element 2, asphere |
| 4 | 4.10394 | d4 | air | asphere |
| 5 | 6.81608 | 2.07892 | 1.52438 / 52.2 | element 3, asphere |
| 6 | -4.8384 | d6 | air | asphere |
| 7 | -18.5146 | 0.8 | 1.62627 / 24.01 | element 4, asphere |
| 8 | infinity | 0.3 | air |  |
| 9 | infinity | 15.0526 | 1.49329 / 57.82 | element 5 |
| 10 | -9.54608 | 0.7 | air |  |
| 11 | infinity | 0.45 | 1.51872 / 64.2 | element 6 |
| 12 | infinity | 0.45 | 1.51872 / 64.2 | element 7 |
| 13 | infinity | 1.5 | air |  |
| 14 | infinity | 21 | 1.49329 / 57.82 | element 8 |
| 15 | infinity | 0.3 | air |  |
| 16 | 15.358 | 1.65 | 1.49329 / 57.82 | element 9 |
| 17 | -17.82 | 11 | air | asphere |
| 18 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 35.9215 | 1.32865E-03 | -6.8853E-06 | -3.7166E-07 | 0 | 0 |
| 2 | -4.34277 | 1.05992E-03 | -4.2167E-06 | -4.3285E-07 | 0 | 0 |
| 3 | -0.708229 | 1.01481E-03 | 1.5458E-05 | 1.3201E-05 | 0 | 6E-09 |
| 4 | -5.61676 | 3.7003E-04 | -7.5653E-05 | 1.9904E-05 | 0 | 0 |
| 5 | -5.63468 | 2.17338E-03 | -4.8888E-05 | 4.1878E-06 | 0 | 0 |
| 6 | -2.9693 | 1.0528E-04 | 1.5443E-04 | -6.2566E-06 | 0 | 0 |
| 7 | 3.74155 | 7.0528E-04 | 5.1159E-05 | -9.7758E-06 | 0 | 0 |
| 17 | 0 | 2.5143E-04 | -1.2508E-06 | -5E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2W | lateral magnification of the second lens unit | position 1 | -0.568 |  | 0.02 | printed | table 7 in text.md |
| m_3W | lateral magnification of the third lens unit | position 1 | -0.633 |  | 0.02 | printed | table 7 in text.md |
| m_2T | lateral magnification of the second lens unit | position 2 | -1.345 |  | 0.045 | printed | table 7 in text.md |
| m_3T | lateral magnification of the third lens unit | position 2 | -1.269 |  | 0.06 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the glass behind surface 3 is printed as 1.53799 / 39.7, which is the glass of
  Example 3. With 1.5785 / 33, the glass of the same lens in Example 1, the four printed
  magnifications of the second and third lens unit follow within 2 %, and rays through the whole
  pupil leave nearly parallel over the field at both ends. As printed the magnifications are up to
  30 % off.
- Index at the e line, 546.1 nm.
- The printed magnifications of the lens units follow within 2 %, and better if the first lens has
  the index 1.4913 of the d line instead of 1.49329; so they seem to be calculated for another
  color.
- The image lies in the stated frame inside the prisms, which are drawn unfolded.
- With the printed numbers the light leaves with -0.97, -0.25 dioptres for a distant object.
- The patent prints .epsilon. = 1 + K. The table has K.
- The table was read by an AI from the text of the patent and traced before it was taken.
