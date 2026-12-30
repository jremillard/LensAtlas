# Zoom lens, 8 elements, 29.6 to 83.9 mm, f/4.2 to 5.7

- lens: US4936661A/table-v
- source: US4936661A
- example: Table V in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.6 to 83.9
- f_number: 4.2 to 5.7
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Opcon Associates, Inc. from the patent "Zoom lens with short back focal length". It
has 8 elements and 1 aspheric surface. The focal length is 29.6 to 83.9 mm at f/4.2 to 5.7. The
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

| position | focal length | F-number | d3 | d8 | d13 |
|---|---|---|---|---|---|
| 1 | 29.6 | 4.2 | 14.58 | 12.4 | 6 |
| 2 | 50 | not given | 11.23 | 7.25 | 22.6 |
| 3 | 83.9 | 5.7 | 0.93 | 7.32 | 38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.873 | 1.22 | 1.7762 / 49.4 | element 1 |
| 2 | 39.167 | 3.19 | 1.7231 / 29.3 | element 2 |
| 3 | -160.09 | d3 | air |  |
| 4 | 18.891 | 3.56 | 1.6256 / 57.9 | element 3 |
| 5 | -256.28 | 0.098 | air | asphere |
| 6 | 96.13 | 1.32 | 1.855 / 23.6 | element 4 |
| 7 | 24.799 | 10.532 | 1.4891 / 70.2 | element 5 |
| 8 | -22.205 | d8 | air |  |
| 9 | -79.728 | 2.83 | 1.7444 / 52.4 | element 6 |
| 10 | 34.345 | 3.57 | 1.6942 / 30.9 | element 7 |
| 11 | -44.971 | 3.3 | air |  |
| 12 | -13.929 | 1.04 | 1.7762 / 49.4 | element 8 |
| 13 | -190.16 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | 4.1714E-05 | -3.6063E-08 | -4.6394E-09 | 2.2854E-10 | -3.3844E-12 | 1.6804E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.6 | mm | 0.118 | printed | Table V in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table V in text.md |
| f_3 | focal length | position 3 | 83.9 | mm | 0.336 | printed | Table V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent says that this lens is scaled for a picture diagonal of 43.2 mm; half of that is
  used.
- The patent gives refractive indices and Abbe numbers for the e line (546.1 nm).
- The lenses are scaled for a picture diagonal of 43.2 mm.
- D to I are taken as the terms of 4th to 14th order of the asphere, without a conic constant.
- The printed image distance is the place of best focus. It is up to 0.28 mm away from the paraxial
  focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
