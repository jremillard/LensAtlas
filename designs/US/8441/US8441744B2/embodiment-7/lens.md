# Miniature camera lens, 4 elements, 4.23 mm, f/2.8

- lens: US8441744B2/embodiment-7
- source: US8441744B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 2.8
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
4 elements and 8 aspheric surfaces. The focal length is 4.23 mm at f/2.8, with a half field of 33.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.493 | 0.493 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.0147 | 0.06 | air | asphere |
| 4 | 12.7664 | 0.275 | 1.544 / 55.9 | element 2, asphere |
| 5 | -8.5694 | 0.402 | air | asphere |
| 6 | -1.25378 | 0.62 | 1.65 / 21.4 | element 3, asphere |
| 7 | -2.22094 | 0.595 | air | asphere |
| 8 | 2.36265 | 0.895 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.04315 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.827863 | -2.36627E-03 | -2.0652E-02 | 6.71879E-02 | -4.65335E-01 | 2.37628E-01 | 1.38137E-01 | -3.34711E-01 |
| 3 | 20.7653 | -3.20616E-01 | -1.31133E-01 | 4.69845E-01 | -2.69503E-01 | -2.17433E-01 | -9.49384E-02 | 1.98731E-01 |
| 4 | -274.9 | -3.5071E-01 | 2.19363E-01 | 5.57827E-01 | -1.06159E-01 | -2.94214E-01 | -4.87397E-01 | 6.09278E-01 |
| 5 | -1 | -1.69172E-01 | 2.6824E-01 | 4.54639E-01 | -7.23793E-01 | 3.39222E-01 | 1.40351E-02 | -2.11255E-01 |
| 6 | -5.5556 | -5.06381E-01 | 7.20372E-01 | -4.71887E-01 | 1.34561E-01 | -1.46536E-01 | 1.7818E-01 | -3.3754E-01 |
| 7 | 0.443685 | -1.29094E-01 | 2.49296E-01 | -1.108E-01 | 8.21813E-02 | -2.2671E-02 | -3.79752E-02 | 2.32989E-02 |
| 8 | -13.5233 | -1.46738E-01 | 5.70781E-02 | -1.0453E-02 | 2.18394E-04 | -1.22095E-04 | -1.12987E-04 | 5.64775E-05 |
| 9 | -8.01427 | -8.1241E-02 | 2.34216E-02 | -5.1452E-03 | 5.3741E-04 | -1.59629E-05 | -4.16651E-06 | 1.53811E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.47 | mm | 0.0758 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.93 | mm | 0.0474 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2159.54 | mm | 17.3 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -2131.44): a nearly powerless element (f about -2100),
  too sensitive to the rounded radii and index to reproduce -2159.54 exactly.
