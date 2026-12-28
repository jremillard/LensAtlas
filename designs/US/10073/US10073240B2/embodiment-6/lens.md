# Wide-angle lens, 3 elements, 1.68 mm, f/1.8

- lens: US10073240B2/embodiment-6
- source: US10073240B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.68
- f_number: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 1.68 mm at f/1.8,
with a half field of 50 degrees.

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
- Half field: 50.0007 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.366559876 | 1.674 | 1.661 / 20.4 | element 1, asphere |
| 2 | 0.810210192 | 0.682 | air | asphere |
| 3 | infinity | -0.008 | air | stop |
| 4 | 7.991638037 | 1.343 | 1.565 / 58 | element 2, asphere |
| 5 | -3.884654419 | 0.229 | air | asphere |
| 6 | 1.249109886 | 0.744 | 1.565 / 58 | element 3, asphere |
| 7 | -3.535678572 | 0.15 | air | asphere |
| 8 | infinity | 0.85 | 1.517 / 64.13 |  |
| 9 | infinity | 0.868 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.4327687 | -2.929789E-03 | 6.071908E-03 | -2.27461E-03 | 3.539614E-04 |
| 2 | -4.059954 | 1.040482E+00 | -1.204258E+00 | 2.468447E+00 | -6.920383E-01 |
| 4 | 41.07085 | -8.775183E-02 | -2.895657E-01 | 1.293403E+00 | -2.743432E+00 |
| 5 | 11.00291 | -5.0493E-01 | 5.164703E-01 | -3.620101E-01 | 1.044616E-01 |
| 6 | -6.669279 | -5.025961E-02 | 2.752122E-02 | -4.11927E-03 | 4.376235E-04 |
| 7 | -45.34956 | -8.000597E-03 | -1.435143E-03 | 9.455834E-03 | -8.070026E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.68028 | mm | 0.00672 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.243576 | mm | 0.0259 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.8087 | mm | 0.0385 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.725643 | mm | 0.0138 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
