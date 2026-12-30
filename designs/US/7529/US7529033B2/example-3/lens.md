# Projection lens, 16 elements, focal length 1

- lens: US7529033B2/example-3
- source: US7529033B2
- example: Table 3 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1
- half_field_deg: 56.15
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 16 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 56.15 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | half field (deg) | d2 | d10 | d30 |
|---|---|---|---|---|---|---|
| 1 | 1 | 117.4 | 56.15 | 0.5738 | 22.3562 | 0.0002352707 |
| 2 | 1 | 128.8 | 56.15 | 0.5552 | 22.3473 | 0.0004332157 |
| 3 | 1 | 151.5 | 56.15 | 0.5357 | 22.3384 | 0.0002489219 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.315 | 1.4656 | 1.491 / 57.6 | element 1, asphere |
| 2 | 113.4166 | d2 | air | asphere |
| 3 | 19.797 | 0.7106 | 1.6968 / 55.5 | element 2 |
| 4 | 7.4568 | 2.9385 | air |  |
| 5 | 44.4137 | 0.533 | 1.62041 / 60.3 | element 3 |
| 6 | 5.7756 | 3.3509 | air |  |
| 7 | -11.8875 | 0.4486 | 1.497 / 81.6 | element 4 |
| 8 | 6.1685 | 4.6013 | 1.69895 / 30.1 | element 5 |
| 9 | -6.1685 | 0.3997 | 1.84666 / 23.8 | element 6 |
| 10 | -717.8035 | d10 | air |  |
| 11 | 10.1505 | 0.6363 | 1.62004 / 36.3 | element 7 |
| 12 | 67.1454 | 3.5531 | air |  |
| 13 | infinity | 3.1238 | air | stop |
| 14 | -6.1346 | 0.2888 | 1.804 / 46.6 | element 8 |
| 15 | -27.2063 | 0.0444 | air |  |
| 16 | 4.8306 | 1.7763 | 1.6398 / 34.5 | element 9 |
| 17 | -4.3956 | 0.2221 | 1.804 / 46.6 | element 10 |
| 18 | 3.5776 | 1.9192 | 1.497 / 81.6 | element 11 |
| 19 | -4.1451 | 0.0444 | air |  |
| 20 | -8.0752 | 0.5996 | 1.51007 / 56.2 | element 12, asphere |
| 21 | -11.6868 | 0.0444 | air | asphere |
| 22 | 11.9634 | 1.6512 | 1.48749 / 70.2 | element 13 |
| 23 | -3.4939 | 0.2221 | 1.7859 / 44.2 | element 14 |
| 24 | 4.9855 | 1.4855 | 1.51633 / 64.1 | element 15 |
| 25 | -13.8531 | 0.0666 | air |  |
| 26 | 11.2459 | 1.6534 | 1.497 / 81.6 | element 16 |
| 27 | -5.4975 | 1.4079 | air |  |
| 28 | infinity | 4.941 | 1.58913 / 61.1 | glass block or cover glass |
| 29 | infinity | 4.9632 | 1.5168 / 64.2 | glass block or cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.9334E-03 | 1.2155E-03 | 1.1038E-04 | -1.0895E-04 | 1.8307E-05 | -9.8591E-07 | -5.5122E-08 | 9.4861E-09 | -4.1053E-10 | 5.4154E-12 |
| 2 | -3.7978 | 2.6695E-03 | 1.5322E-03 | -3.971E-04 | 4.3215E-05 | 2.7172E-07 | -1.0444E-06 | 1.0618E-07 | 5.9712E-09 | -1.3742E-09 | 5.4108E-11 |
| 20 | 0 | 0 | 3.0774E-03 | -5.7463E-03 | 3.546E-03 | 4.9393E-04 | -1.3662E-03 | 5.1962E-04 | -6.1998E-05 | 0 | 0 |
| 21 | 0 | 0 | 4.3644E-03 | -7.972E-03 | 7.6558E-03 | -3.4579E-03 | 6.4321E-04 | 8.845E-06 | -1.37E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 2.00 to 2.5.
- The positions are the projection distances of the table.
- Surface 21, A9: the patent prints 8.845 x 10^-5, used is 8.845 x 10^-6. With the printed value the
  rays are nowhere near a focus; with the corrected one they are sharp over the whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.
