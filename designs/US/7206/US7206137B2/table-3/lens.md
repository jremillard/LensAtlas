# Zoom lens, 17 elements, 6 to 105 mm, f/2.88 to 4.6

- lens: US7206137B2/table-3
- source: US7206137B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 105
- f_number: 2.88 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Taking optical system and image
sensing apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 6 to 105 mm at
f/2.88 to 4.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.88 | not given | 1 | 40.107 | 2.694 | 1.482 |
| 2 | 25.1 | 4 | not given | 18.762 | 13.774 | 2.883 | 9.864 |
| 3 | 105 | 4.6 | not given | 30.324 | 1.3 | 11.06 | 2.599 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.712 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 35.515 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 35.515 | 5.135 | 1.497 / 81.61 | element 3 |
| 4 | -351.24 | 0.1 | air |  |
| 5 | 33.93 | 3.66 | 1.72916 / 54.67 | element 4 |
| 6 | 106.693 | d6 | air |  |
| 7 | 190.681 | 1.1 | 1.7725 / 49.77 | element 5, asphere |
| 8 | 10.025 | 6.192 | air |  |
| 9 | -9.809 | 1 | 1.497 / 81.61 | element 6 |
| 10 | 32.768 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 32.768 | 2.481 | 1.84666 / 23.78 | element 8 |
| 12 | -66.763 | d12 | air |  |
| 13 | infinity | 1.8 | air | stop |
| 14 | 10.923 | 3.635 | 1.58913 / 61.25 | element 9, asphere |
| 15 | -28.036 | 0.01 | 1.514 / 42.83 | element 10 |
| 16 | -28.036 | 2.4 | 1.8061 / 33.27 | element 11 |
| 17 | 45.9 | 1 | air |  |
| 18 | 19.625 | 2.5 | 1.497 / 81.61 | element 12 |
| 19 | -57.497 | 8.334 | air |  |
| 20 | -6.587 | 1.2 | 1.53048 / 55.72 | element 13, asphere |
| 21 | -13.059 | d21 | air | asphere |
| 22 | 20.706 | 3.076 | 1.48749 / 70.44 | element 14 |
| 23 | -12.08 | 0.01 | 1.514 / 42.83 | element 15 |
| 24 | -12.08 | 2.006 | 1.80518 / 25.46 | element 16 |
| 25 | -19.021 | d25 | air |  |
| 26 | -25.419 | 1.56 | 1.53048 / 55.72 | element 17, asphere |
| 27 | -18.182 | 1 | air | asphere |
| 28 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 4.8037046E-05 | -1.2998324E-09 | -3.2660067E-09 | 3.672688E-11 | -5.9543386E-14 |
| 14 | 0 | -4.4372786E-05 | -2.0247616E-07 | 4.3913988E-09 | -6.0699374E-10 | 1.5490022E-11 |
| 20 | 0 | -3.6655741E-04 | 2.5220861E-05 | 1.7418822E-07 | -2.912675E-09 | 0 |
| 21 | 0 | -2.4718709E-04 | 2.0036043E-05 | -1.1982312E-07 | 0 | 0 |
| 26 | 0 | 4.0122081E-04 | 5.3569246E-06 | -3.1021429E-07 | -2.0511969E-08 | 0 |
| 27 | 0 | 6.7276552E-04 | 1.6243678E-05 | -1.2561839E-06 | -6.7194647E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 25.1 | mm | 0.1 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: no angle or image height is printed.
- d6, d12, d21, d25: the table prints three values joined by "~", for the three positions.
