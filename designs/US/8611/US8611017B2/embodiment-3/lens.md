# Zoom lens, 7 elements, 4.7 to 13.4 mm, f/3.77 to 5.17

- lens: US8611017B2/embodiment-3
- source: US8611017B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 13.4
- f_number: 3.77 to 5.17
- half_field_deg: 34.63 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system and image pickup device having
the same". It has 7 elements and 11 aspheric surfaces. The focal length is 4.7 to 13.4 mm at f/3.77
to 5.17, with a half field of 34.63 to 12.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7002 | 3.7709 | 34.63 | 6.30989 | 1.52559 | 1.50804 | 0.36024 |
| 2 | 7.8999 | 4.0924 | 20.12 | 3.55502 | 4.44885 | 0.77439 | 0.92574 |
| 3 | 13.4001 | 5.1741 | 12.3 | 0.4032 | 4.74336 | 0.32148 | 4.23602 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.0201 | 0.5005 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 9.5566 | 0.2606 | 1.63387 / 23.38 | element 2, asphere |
| 3 | 14.1833 | d3 | air | asphere |
| 4 | 3.0008 | 0.8458 | 1.54454 / 55.9 | element 3, asphere |
| 5 | -19640 | 0.2 | air |  |
| 6 | infinity | 0.1518 | air | stop |
| 7 | 4.4399 | 0.7801 | 1.54454 / 55.9 | element 4, asphere |
| 8 | -378.8363 | 0.1675 | air | asphere |
| 9 | -389.6943 | 0.4786 | 1.60687 / 27.03 | element 5 |
| 10 | 2.6295 | d10 | air | asphere |
| 11 | -202800 | 1.4167 | 1.54454 / 55.9 | element 6, asphere |
| 12 | -2.9832 | d12 | air | asphere |
| 13 | -3.686 | 0.6942 | 1.54454 / 55.9 | element 7, asphere |
| 14 | -8766.4733 | d14 | air | asphere |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 8.8053 | 1.9481E-03 | -8.6255E-05 | 5.9958E-06 | 0 |
| 2 | 0.0077 | -1.7118E-04 | 1.2258E-04 | 0 | 0 |
| 3 | 2.2663 | 8.7413E-04 | -8.3672E-05 | 8.618E-06 | 0 |
| 4 | 0.5702 | 3.9549E-04 | -6.7297E-05 | 1.2869E-04 | -6.305E-06 |
| 7 | -0.1587 | -1.4584E-02 | -4.8736E-03 | 1.1968E-03 | -5.3555E-04 |
| 8 | 101500 | -7.1816E-03 | -6.1465E-04 | 0 | 0 |
| 10 | -0.3103 | 3.3139E-03 | -3.3326E-03 | 1.2384E-03 | 0 |
| 11 | -1934000000 | -5.5394E-03 | -1.2191E-03 | 1.2173E-04 | 0 |
| 12 | -4.7468 | -1.352E-02 | 7.0373E-04 | 0 | 0 |
| 13 | -9.7335 | -7.2321E-03 | 2.0854E-03 | -1.1702E-04 | 0 |
| 14 | -854400000.0 | 2.4465E-03 | -1.7766E-04 | -2.2458E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7002 | mm | 0.0188 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.024 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 34.63 deg, position 1 | 2.9 | mm | 0.058 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 7.8999 | mm | 0.0316 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.5895 | mm | 0.00636 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 13.4001 | mm | 0.0536 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.8999 | mm | 0.0196 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: K of surface 14 is -8.544E+08, the patent text has 8.544E+08. With the printed
  plus sign the surface ends 0.3 mm from the axis, with the minus sign all rays pass and the picture
  is sharp; the similar surfaces of the other embodiments have large negative values.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
