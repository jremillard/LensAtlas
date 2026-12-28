# Miniature camera lens, 4 elements, 3.11 mm, f/2.8

- lens: US8405755B2/embodiment-5
- source: US8405755B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: 2.8
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.11 mm at f/2.8, with a
half field of 35.8 degrees.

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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.065 | air | stop |
| 2 | 1.52574 | 0.462 | 1.53 / 55.8 | element 1, asphere |
| 3 | 36.28095 | 0.556 | air | asphere |
| 4 | -0.91435 | 0.303 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.88853 | 0.14 | air | asphere |
| 6 | 3.77949 | 0.764 | 1.53 / 55.8 | element 3, asphere |
| 7 | -2.25755 | 0.151 | air | asphere |
| 8 | 1.02089 | 0.396 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.69932 | 0.663 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.67821 | -7.19156E-03 | -1.02054E-01 | 8.78492E-01 | -4.46307E+00 | 5.79062E+00 | 5.84685E+00 | -1.30278E+01 |
| 3 | 559.744 | -1.17689E-01 | -6.70654E-03 | -4.44025E-01 | 4.40093E-01 | -1.07213E+00 | 3.09655E+00 | -3.16889E+00 |
| 4 | -5.12257 | -8.35842E-01 | 2.10522E+00 | -3.77587E+00 | 5.47187E+00 | -6.16972E+00 | 5.14749E+00 | -2.27569E+00 |
| 5 | 0.448878 | -1.8791E-01 | 8.79599E-01 | -1.40392E+00 | 1.83734E+00 | -1.44541E+00 | 6.32747E-01 | -1.2837E-01 |
| 6 | 5.34608 | -7.12609E-02 | 1.33012E-01 | -1.49377E-01 | 6.28195E-02 | 2.46559E-03 | -9.83504E-03 | 1.99904E-03 |
| 7 | -0.781823 | 4.77009E-02 | 4.60609E-02 | -4.62243E-02 | 9.23869E-03 | 2.35078E-03 | -6.81741E-04 | -4.1246E-05 |
| 8 | -3.69025 | -2.26989E-01 | 1.25962E-01 | -5.77616E-02 | 1.84792E-02 | -2.77275E-03 | 1.4116E-04 | -2.24077E-06 |
| 9 | -2.78243 | -1.61585E-01 | 7.72381E-02 | -2.4642E-02 | 3.0913E-03 | 6.55613E-04 | -2.45974E-04 | 2.46748E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0124 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.11 | mm | 0.0249 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.31 | mm | 0.0585 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
