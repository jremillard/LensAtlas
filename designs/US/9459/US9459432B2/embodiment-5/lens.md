# Wide-angle lens, 6 elements, 1.37 mm

- lens: US9459432B2/embodiment-5
- source: US9459432B2
- example: Embodiment 5, Tables 9 and 10, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens by Nidec Sankyo with six lenses, mostly of plastic, for a view of 150 degrees. The
last two lenses are cemented and aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.067 | 1 | 1.49154 / 57.8 | element 1 |
| 2 | 2.751 | 1.952 | air | asphere |
| 3 | -67.288 | 0.8 | 1.53157 / 55.7 | element 2, asphere |
| 4 | 1.279 | 0.912 | air | asphere |
| 5 | 9.011 | 1.054 | 1.63551 / 24.0 | element 3, asphere |
| 6 | -13.958 | 1.211 | 1.53157 / 55.7 | element 4 |
| 7 | -2.537 | 0.1 | air | asphere |
| 8 | infinity | 0.194 | air | stop |
| 9 | 2.562 | 2.664 | 1.53157 / 55.7 | element 5, asphere |
| 10 | -0.943 | 0.8 | 1.63551 / 24.0 | element 6, asphere |
| 11 | -3.122856 | 0.5 | air | asphere |
| 12 | infinity | 0.7 | 1.51680 / 64.2 | element 7 |
| 13 | infinity | 1.114 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.224369 | 0 | 0 | 0 |
| 3 | 0 | -1.28206E-03 | 1.28522E-05 | 0 |
| 4 | -0.330942 | -8.46675E-03 | -4.44084E-03 | -2.76367E-03 |
| 5 | 0 | -1.13084E-02 | -1.8591E-03 | -1.74634E-03 |
| 7 | 0 | -9.43086E-03 | 1.59032E-04 | 2.15381E-05 |
| 9 | 1.37603 | -1.15536E-02 | -9.20577E-04 | -2.47966E-04 |
| 10 | -0.52478 | -5.59882E-02 | 9.46465E-02 | -2.0574E-03 |
| 11 | -1.18459 | 1.82099E-02 | 9.56688E-03 | 3.80789E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 1.114 | mm | 0.01 | printed | last thickness |
| f_element_1 | focal length of element 1 |  | -6.924 | mm | 0.020772 | printed | Table 9, column f (single lens) |
| f_element_2 | focal length of element 2 |  | -2.352 | mm | 0.007056 | printed | Table 9, column f (single lens) |
| f_element_3 | focal length of element 3 |  | 8.773 | mm | 0.026319 | printed | Table 9, column f (single lens) |
| f_element_4 | focal length of element 4 |  | 5.626 | mm | 0.016878 | printed | Table 9, column f (single lens) |
| f_element_5 | focal length of element 5 |  | 1.761 | mm | 0.005283 | printed | Table 9, column f (single lens) |
| f_element_6 | focal length of element 6 |  | -2.479 | mm | 0.007437 | printed | Table 9, column f (single lens) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length of the whole lens and no F-number. The focal length of the table
  is 1.370 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
