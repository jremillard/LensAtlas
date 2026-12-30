# Zoom lens, 4 elements, 35.69 to 68.44 mm, f/3.5 to 6.8

- lens: US4936661A/table-ii
- source: US4936661A
- example: Table II in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.69 to 68.44
- f_number: 3.5 to 6.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Opcon Associates, Inc. from the patent "Zoom lens with short back focal length". It
has 4 elements and 1 aspheric surface. The focal length is 35.69 to 68.44 mm at f/3.5 to 6.8. The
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

| position | focal length | F-number | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 35.69 | 3.5 | 25.36 | 0.1 | 5.99 |
| 2 | 49.97 | not given | 19.22 | 3 | 18.13 |
| 3 | 68.44 | 6.8 | 14.76 | 4.69 | 37.95 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.348 | 4.071 | 1.855 / 23.64 | element 1 |
| 2 | -22.981 | 0.2 | air |  |
| 3 | 30.37 | 9 | 1.566 / 63.7 | element 2 |
| 4 | -17.885 | d4 | air | asphere |
| 5 | -24.49 | 0.7 | 1.841 / 38.6 | element 3 |
| 6 | 80.551 | d6 | air |  |
| 7 | 66.614 | 3 | 1.759 / 28.4 | element 4 |
| 8 | 1139.812 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 4.92885E-05 | -1.1174E-07 | -2.0296E-08 | 1.2881E-09 | -2.6697E-11 | 1.8975E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.69 | mm | 0.143 | printed | Table II in text.md |
| f_2 | focal length | position 2 | 49.97 | mm | 0.2 | printed | Table II in text.md |
| f_3 | focal length | position 3 | 68.44 | mm | 0.274 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent says that this lens is scaled for a picture diagonal of 43.2 mm; half of that is
  used.
- The patent gives refractive indices and Abbe numbers for the e line (546.1 nm).
- The lenses are scaled for a picture diagonal of 43.2 mm.
- D to I are taken as the terms of 4th to 14th order of the asphere, without a conic constant.
- The printed image distance is the place of best focus. It is up to 0.79 mm away from the paraxial
  focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
