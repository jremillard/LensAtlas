# Miniature camera lens, 5 elements, 3.52 mm, f/2.2

- lens: US8611023B2/embodiment-2
- source: US8611023B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.52
- f_number: 2.2
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.52 mm at f/2.2, with a
half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.163 | air | stop |
| 2 | 1.62566 | 0.636 | 1.544 / 55.9 | element 1, asphere |
| 3 | 23.1214 | 0.157 | air | asphere |
| 4 | 33.8856 | 0.331 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.30205 | 0.141 | air | asphere |
| 6 | 2.11075 | 0.285 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.2813 | 0.141 | air | asphere |
| 8 | 5.6486 | 1.372 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.83938 | 0.177 | air | asphere |
| 10 | -3.8331 | 0.3 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.89464 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -7.10592 | 2.1514E-01 | -1.79989E-01 | 1.9304E-01 | -1.2989E-01 | 3.41999E-02 | -2.42747E-02 |
| 3 | -1 | -2.2319E-02 | -2.82278E-02 | -9.22139E-02 | 5.23149E-02 | -8.40781E-02 | 1.78025E-03 |
| 4 | -20 | -1.07172E-01 | -7.66487E-02 | 1.76192E-01 | -6.90089E-01 | 8.26466E-01 | -3.89762E-01 |
| 5 | -7.93898 | -4.31192E-02 | -1.67402E-02 | 1.63943E-01 | -4.50011E-01 | 4.35152E-01 | -1.45067E-01 |
| 6 | -0.217779 | -1.90672E-01 | -4.34381E-02 | 2.82914E-01 | -4.0288E-01 | 1.9978E-01 | -2.05908E-02 |
| 7 | -0.962428 | -1.30866E-01 | -7.42532E-02 | 1.26526E-01 | -6.58647E-02 | 4.18254E-02 | -1.02045E-02 |
| 8 | -1 | -1.51088E-02 | 3.07202E-02 | -2.14144E-01 | 3.10583E-01 | -1.68513E-01 | 3.23821E-02 |
| 9 | -4.84193 | -1.03449E-01 | 1.22672E-01 | -1.2467E-01 | 6.75383E-02 | -1.6749E-02 | 1.34082E-03 |
| 10 | 2.67056 | -8.6064E-02 | -4.70149E-02 | 3.17395E-02 | -1.02564E-02 | -1.79212E-03 | 1.42931E-03 |
| 11 | -7.49164 | -1.06739E-01 | 3.93416E-02 | -1.31631E-02 | 2.10242E-03 | -1.28308E-04 | 7.91903E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.52 | mm | 0.0141 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 32.66 | mm | 0.261 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.33 | mm | 0.0106 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
