# Wide-angle lens, 4 elements, 0.68 mm

- lens: US10816779B2/embodiment-4
- source: US10816779B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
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
| 1 | -28.2493 | 0.2 | 1.62 / 60.5 | element 1, asphere |
| 2 | 0.4386 | 0.4384 | air | asphere |
| 3 | 0.6569 | 0.6004 | 1.73 / 29 | element 2, asphere |
| 4 | 5.4777 | 0.2692 | air | asphere |
| 5 | infinity | 0.0525 | air | stop in the patent, stop |
| 6 | -13.9752 | 0.2507 | 1.73 / 29 | 5 in the patent, element 3 |
| 7 | -2.3887 | 0.0463 | air | 6 in the patent, asphere |
| 8 | -8.3817 | 0.5735 | 1.62 / 60.5 | 7 in the patent, element 4, asphere |
| 9 | -0.7464 | 0.2379 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4603 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.2861E-02 | -1.753E-02 | 3.5737E-03 | -2.0234E-04 |
| 2 | -0.8693 | -1.0161E+00 | 1.0324E+00 | -1.1898E+00 | 4.4632E-01 |
| 3 | -0.9114 | -3.2963E-01 | -3.1765E-01 | 2.3889E-01 | -3.8146E-02 |
| 4 | -8.7634 | -2.4141E-01 | 6.8635E-01 | -1.1795E+00 | 6.8117E-01 |
| 7 | -4.6553 | -1.0103E+00 | 1.6547E+01 | -5.9732E+01 | 6.5549E+01 |
| 8 | -0.8111 | -1.8476E+00 | 1.441E+01 | -3.7633E+01 | 3.14E+01 |
| 9 | 0.0311 | 2.3278E-01 | 1.5256E-01 | -1.2404E+00 | 4.0794E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.68 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.69 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.97 | mm | 0.00776 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.91 | mm | 0.0313 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.28 | mm | 0.0102 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
