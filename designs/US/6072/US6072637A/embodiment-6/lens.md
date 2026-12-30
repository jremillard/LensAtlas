# Zoom lens, 8 elements, 39.1 mm, f/4.12

- lens: US6072637A/embodiment-6
- source: US6072637A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.1
- f_number: 4.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 5
aspheric surfaces. The focal length is 39.1 mm at f/4.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.525 | 2.5 | 1.84666 / 23.82 | element 1 |
| 2 | 24.445 | 0.5 | air | asphere |
| 3 | 27.548 | 4.803 | 1.5168 / 64.2 | element 2 |
| 4 | 705.373 | 3.24 | air |  |
| 5 | 53.635 | 1.7 | 1.807 / 39.79 | element 3, asphere |
| 6 | 13.245 | 0.5 | air |  |
| 7 | 13.812 | 4.5 | 1.78472 / 25.75 | element 4 |
| 8 | 79.869 | 9 | air | asphere |
| 9 | infinity | 11 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.7 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 21.462 | 1.735 | 1.84666 / 23.82 | element 5 |
| 13 | 13.705 | 0.3 | air |  |
| 14 | 14.306 | 4.7 | 1.51728 / 69.43 | element 6 |
| 15 | -21.883 | 0.2 | air | asphere |
| 16 | infinity | 24.11 | air |  |
| 17 | 93.734 | 4.5 | 1.84666 / 23.82 | element 7, asphere |
| 18 | -26.808 | 3.5 | air |  |
| 19 | -94.422 | 1.2 | 1.744 / 44.93 | element 8 |
| 20 | 125.57 | -18.683511 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -9.3771E-07 | 9.8042E-09 | -1.5774E-10 | 9.5526E-13 | -2.1664E-15 |
| 5 | 0 | 1.6117E-05 | -8.2379E-09 | 4.7967E-10 | -2.3226E-12 | -2.7882E-15 |
| 8 | 0 | 2.8766E-05 | 3.1932E-08 | 2.3659E-09 | -1.1119E-11 | -3.0194E-14 |
| 15 | 0 | 1.0069E-05 | 4.2316E-07 | -1.6964E-08 | 2.2839E-10 | -4.6096E-14 |
| 17 | 0 | 6.1828E-06 | -1.1148E-07 | 3.4762E-09 | -1.6648E-11 | -4.2342E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.1 | mm | 0.156 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 8, 16 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- Misprint corrected: the radius of surface 19 is printed as -14.422 and taken as -94.422. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
