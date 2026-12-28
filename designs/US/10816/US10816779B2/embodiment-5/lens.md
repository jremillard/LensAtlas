# Wide-angle lens, 4 elements, 0.68 mm

- lens: US10816779B2/embodiment-5
- source: US10816779B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.68
- f_number: not given
- half_field_deg: 61.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Wide-angle lens assembly and
imaging device". It has 4 elements and 7 aspheric surfaces. The focal length is 0.68 mm, with a half
field of 61.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 61.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.0795 | 0.2 | 1.62 / 60.5 | element 1, asphere |
| 2 | 0.4713 | 0.4562 | air | asphere |
| 3 | 0.7418 | 0.6898 | 1.73 / 29 | element 2, asphere |
| 4 | 10 | 0.3232 | air | asphere |
| 5 | infinity | 0.03 | air | stop in the patent, stop |
| 6 | infinity | 0.2 | 1.73 / 29 | 5 in the patent, element 3 |
| 7 | 1000 | 0.033 | air | 6 in the patent, asphere |
| 8 | 10 | 0.5515 | 1.62 / 60.5 | 7 in the patent, element 4, asphere |
| 9 | -0.6939 | 0.3483 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4603 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.1398 | 4.7973E-02 | -1.0224E-02 | 1.514E-03 | -7.3163E-05 |
| 2 | -0.8628 | -8.7995E-01 | 6.1362E-01 | -4.1191E-01 | 6.8569E-02 |
| 3 | -0.8535 | -3.0055E-01 | -3.1851E-01 | 3.2903E-01 | -9.0886E-02 |
| 4 | 0.000000000000018804 | -1.0565E-01 | 1.0654E-01 | -8.5674E-02 | 3.4701E-02 |
| 7 | -0.00015857 | -1.3472E+00 | 2.202E+01 | -1.2231E+02 | 2.4478E+02 |
| 8 | 0.00000000000025398 | -1.8844E+00 | 1.5765E+01 | -6.1092E+01 | 6.9079E+01 |
| 9 | 0.1353 | 4.497E-01 | -4.7344E-01 | 1.3197E+00 | 1.6156E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.68 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.73 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.06 | mm | 0.00848 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1368.7 | mm | 10.9 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.07 | mm | 0.00856 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
