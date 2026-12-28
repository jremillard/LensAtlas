# Wide-angle lens, 4 elements, 0.66 mm

- lens: US10816779B2/embodiment-3
- source: US10816779B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.66
- f_number: not given
- half_field_deg: 61.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Wide-angle lens assembly and
imaging device". It has 4 elements and 7 aspheric surfaces. The focal length is 0.66 mm, with a half
field of 61.1 degrees.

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
- Half field: 61.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.3003 | 0.2 | 1.62 / 60.5 | element 1, asphere |
| 2 | 0.4649 | 0.453 | air | asphere |
| 3 | 0.7542 | 0.7358 | 1.73 / 29 | element 2, asphere |
| 4 | -1000 | 0.3348 | air | asphere |
| 5 | infinity | 0.03 | air | stop in the patent, stop |
| 6 | infinity | 0.237 | 1.73 / 29 | 5 in the patent, element 3 |
| 7 | -5.1326 | 0.0565 | air | 6 in the patent, asphere |
| 8 | -1000 | 0.5499 | 1.62 / 60.5 | 7 in the patent, element 4, asphere |
| 9 | -0.7175 | 0.245 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4603 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.7707 | 2.7248E-02 | -2.6552E-03 | -1.7659E-04 | 7.0355E-05 |
| 2 | -0.8772 | -7.6623E-01 | 3.4205E-01 | -1.5399E-01 | -4.3428E-03 |
| 3 | -0.8216 | -2.2451E-01 | -2.5472E-01 | 2.9277E-01 | -1.1426E-01 |
| 4 | -5 | 3.3559E-02 | -3.4016E-02 | 6.7448E-02 | -7.125E-02 |
| 7 | -5.9969 | -3.3986E-01 | 7.7215E+00 | -7.274E+00 | -8.8425E+01 |
| 8 | -7.5 | -9.7503E-01 | 5.9626E+00 | -5.1273E+00 | -2.0372E+01 |
| 9 | 0.0702 | 3.0213E-01 | 7.1026E-01 | -3.0974E+00 | 8.0004E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.66 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.72 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.03 | mm | 0.00824 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.03 | mm | 0.0562 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.16 | mm | 0.00928 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
