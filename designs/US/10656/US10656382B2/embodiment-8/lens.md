# Wide-angle lens, 5 elements, 1.51 mm, f/2.22

- lens: US10656382B2/embodiment-8
- source: US10656382B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.51
- f_number: 2.22
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.51 mm at f/2.22, with a half field of 55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.435 | 0.389 | 1.544 / 56 | element 1, asphere |
| 2 | 1.33 | 0.841 | air | asphere |
| 3 | infinity | -0.044 | air | stop |
| 4 | 1.696 | 0.817 | 1.544 / 56 | element 2, asphere |
| 5 | -2.702 | 0.121 | air | asphere |
| 6 | 1.784 | 0.25 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.715 | 0.115 | air | asphere |
| 8 | -7.003 | 0.808 | 1.544 / 56 | element 4, asphere |
| 9 | -0.795 | 0.05 | air | asphere |
| 10 | 1.179 | 0.32 | 1.66 / 20.4 | element 5, asphere |
| 11 | 0.573 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.436 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -29.334 | 2.9571E-01 | -2.444E-01 | 1.7144E-01 | -7.7202E-02 | 1.3637E-02 | 0 | 0 |
| 2 | -20.923 | 1.372E+00 | -2.1536E+00 | 3.9535E+00 | -2.7651E+00 | 0 | 0 | 0 |
| 4 | -3.1355 | 4.3044E-02 | -3.2606E-01 | 9.8234E-01 | -4.417E+00 | 0 | 0 | 0 |
| 5 | -1.0001 | -9.4174E-01 | 1.5848E+00 | -3.3334E+00 | 4.1912E+00 | -3.7057E+00 | 0 | 0 |
| 6 | -35.468 | -6.3886E-01 | -8.0699E-01 | 1.2597E+00 | -1.2813E+00 | -2.3713E-01 | 0 | 0 |
| 7 | -3.2078 | -5.3268E-01 | 3.0716E-01 | -1.1662E-01 | 7.9288E-02 | -4.2467E-02 | 0 | 0 |
| 8 | -1 | 9.4445E-02 | -3.9404E-01 | 8.4018E-01 | -9.878E-01 | 6.1182E-01 | -1.4104E-01 | 0 |
| 9 | -4.3868 | -8.5004E-01 | 2.481E+00 | -5.8075E+00 | 8.5429E+00 | -7.3425E+00 | 3.4194E+00 | -6.4937E-01 |
| 10 | -16.42 | -5.9618E-01 | 4.0417E-01 | -4.3957E-01 | 5.9587E-01 | -5.3247E-01 | 2.3628E-01 | -3.7447E-02 |
| 11 | -4.2946 | -4.6913E-01 | 5.2692E-01 | -4.1955E-01 | 2.197E-01 | -7.2826E-02 | 1.3558E-02 | -1.0701E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.51 | mm | 0.00604 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.54 | mm | 0.0203 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.05 | mm | 0.0164 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 150.7 | mm | 1.21 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.58 | mm | 0.0126 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.14 | mm | 0.0171 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 152.502): element 3 is nearly afocal (R 1.784/1.715),
  so the printed radii's rounding gives 152.5 instead of 150.70.
