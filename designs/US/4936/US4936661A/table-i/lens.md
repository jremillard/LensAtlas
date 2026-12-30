# Zoom lens, 3 elements, 35.7 to 68.5 mm, f/3.5 to 6.8

- lens: US4936661A/table-i
- source: US4936661A
- example: Table I in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.7 to 68.5
- f_number: 3.5 to 6.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Opcon Associates, Inc. from the patent "Zoom lens with short back focal length". It
has 3 elements and 2 aspheric surfaces. The focal length is 35.7 to 68.5 mm at f/3.5 to 6.8. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d6 |
|---|---|---|---|---|
| 1 | 35.7 | 3.5 | 28.32 | 6 |
| 2 | 50 | not given | 20.84 | 21.2 |
| 3 | 68.5 | 6.8 | 15.79 | 41.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.3416 | 5.157 | 1.85504 / 23.64 | element 1 |
| 2 | -24.109 | 0.1 | air |  |
| 3 | 26.025 | 9.74 | 1.48914 / 70.24 | element 2 |
| 4 | -18.543 | d4 | air | asphere |
| 5 | -27.285 | 0.7 | 1.77621 / 49.4 | element 3, asphere |
| 6 | 245.74 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 4.2262E-05 | 3.0449E-07 | -2.2329E-08 | 1.0317E-09 | -2.2266E-11 | 1.7962E-13 |
| 5 | 0 | 5.9631E-08 | -3.8893E-08 | -4.4722E-10 | 4.091E-12 | 1.9795E-14 | -1.6238E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.7 | mm | 0.143 | printed | Table I in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table I in text.md |
| f_3 | focal length | position 3 | 68.5 | mm | 0.274 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent says that this lens is scaled for a picture diagonal of 43.2 mm; half of that is
  used.
- The patent gives refractive indices and Abbe numbers for the e line (546.1 nm).
- The lenses are scaled for a picture diagonal of 43.2 mm.
- D to I are taken as the terms of 4th to 14th order of the asphere, without a conic constant.
- The printed image distance is the place of best focus. It is up to 0.3 mm away from the paraxial
  focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
