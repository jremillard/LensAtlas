# Zoom lens, 5 elements, 28.9 to 77.69 mm, f/2.9 to 5.7

- lens: US4936661A/table-iii
- source: US4936661A
- example: Table III in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.69
- f_number: 2.9 to 5.7
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Opcon Associates, Inc. from the patent "Zoom lens with short back focal length". It
has 5 elements and 3 aspheric surfaces. The focal length is 28.9 to 77.69 mm at f/2.9 to 5.7. The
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

| position | focal length | F-number | d6 | d10 |
|---|---|---|---|---|
| 1 | 28.9 | 2.9 | 12.4 | 4.4 |
| 2 | 49.99 | not given | 5.71 | 23.1 |
| 3 | 77.69 | 5.7 | 2.45 | 47.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.629 | 3.29 | 1.8118 / 33 | element 1 |
| 2 | -40.598 | 0.16 | air |  |
| 3 | 16.045 | 5.83 | 1.4891 / 70.2 | element 2 |
| 4 | -20.437 | 0.5 | air | asphere |
| 5 | -27.281 | 3.73 | 1.6425 / 59.9 | element 3 |
| 6 | -17.169 | d6 | air | asphere |
| 7 | -77.093 | 5.47 | 1.5705 / 42.6 | element 4, asphere |
| 8 | -44.998 | 4.45 | air |  |
| 9 | -10.834 | 1.22 | 1.7762 / 49.4 | element 5 |
| 10 | -49.535 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 1.482E-04 | -4.078E-07 | -3.0109E-09 | 3.8939E-11 | -8.7499E-13 | 3.5204E-15 |
| 6 | 0 | -1.5875E-06 | 6.0612E-07 | -9.7661E-10 | 4.9962E-11 | -5.6869E-13 | 5.7686E-15 |
| 7 | 0 | 6.0796E-05 | 1.8751E-07 | 4.496E-09 | -7.7549E-12 | -2.7249E-13 | 2.6896E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Table III in text.md |
| f_2 | focal length | position 2 | 49.99 | mm | 0.2 | printed | Table III in text.md |
| f_3 | focal length | position 3 | 77.69 | mm | 0.311 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent says that this lens is scaled for a picture diagonal of 43.2 mm; half of that is
  used.
- The patent gives refractive indices and Abbe numbers for the e line (546.1 nm).
- The lenses are scaled for a picture diagonal of 43.2 mm.
- D to I are taken as the terms of 4th to 14th order of the asphere, without a conic constant.
- The printed image distance is the place of best focus. It is up to 0.36 mm away from the paraxial
  focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
