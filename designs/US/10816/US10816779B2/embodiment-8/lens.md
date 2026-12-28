# Wide-angle lens, 4 elements, 0.67 mm

- lens: US10816779B2/embodiment-8
- source: US10816779B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.67
- f_number: not given
- half_field_deg: 61.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Wide-angle lens assembly and
imaging device". It has 4 elements and 7 aspheric surfaces. The focal length is 0.67 mm, with a half
field of 61.9 degrees.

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
- Half field: 61.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.9092 | 0.2 | 1.62 / 60.5 | element 1, asphere |
| 2 | 0.4463 | 0.4664 | air | asphere |
| 3 | 0.6548 | 0.5624 | 1.73 / 29 | element 2, asphere |
| 4 | 5.0544 | 0.2835 | air | asphere |
| 5 | infinity | 0.03 | air | stop in the patent, stop |
| 6 | infinity | 0.2378 | 1.73 / 29 | 5 in the patent, element 3 |
| 7 | -5.4338 | 0.058 | air | 6 in the patent, asphere |
| 8 | 18.8162 | 0.5665 | 1.62 / 60.5 | 7 in the patent, element 4, asphere |
| 9 | -0.7395 | 0.2193 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4603 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.6806 | 4.8621E-02 | -1.4552E-02 | 2.9565E-03 | -1.9591E-04 |
| 2 | -0.8691 | -9.4738E-01 | 8.2748E-01 | -8.4635E-01 | 2.7612E-01 |
| 3 | -0.9125 | -2.8651E-01 | -4.4019E-01 | 3.253E-01 | -4.6036E-02 |
| 4 | -8.4438 | -2.2599E-01 | 4.9887E-01 | -7.5863E-01 | 4.022E-01 |
| 7 | -0.0000000000000035038 | -7.2952E-01 | 1.3661E+01 | -5.5998E+01 | 6.9977E+01 |
| 8 | -5 | -1.5177E+00 | 8.4172E+00 | -1.2896E+01 | -5.3322E+00 |
| 9 | 0.0939 | 3.0609E-01 | 2.7948E-01 | -3.0901E+00 | 7.924E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.67 | mm | 0.006 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.71 | mm | 0.006 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.98 | mm | 0.00784 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.44 | mm | 0.0595 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.16 | mm | 0.00928 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
