# Camera lens, 5 elements, 12.01 mm, f/2.69

- lens: US10288845B2/embodiment-9
- source: US10288845B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.01
- f_number: 2.69
- half_field_deg: 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 12.01 mm at f/2.69, with a half field of 12.3 degrees.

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
- Half field: 12.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.088 | 2.787 | 1.545 / 56 | element 1, asphere |
| 2 | -13.611 | 0.02 | air | asphere |
| 3 | infinity | 0.142 | air | stop |
| 4 | -5.281 | 0.388 | 1.639 / 23.3 | element 2, asphere |
| 5 | 7.901 | 0.134 | air | asphere |
| 6 | 4.784 | 0.451 | 1.544 / 56 | element 3, asphere |
| 7 | 6.363 | 0.491 | air | asphere |
| 8 | -41.154 | 0.35 | 1.544 / 56 | element 4, asphere |
| 9 | 4.194 | 0.415 | air | asphere |
| 10 | 3.044 | 0.506 | 1.66 / 20.4 | element 5, asphere |
| 11 | 6.297 | 0.501 | air | asphere |
| 12 | infinity | 0.443 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 4.329 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.19631 | -2.108E-03 | 1.2796E-03 | -7.8379E-04 | 2.3389E-04 | -4.0508E-05 | 3.2449E-06 | -9.5691E-08 |
| 2 | 24.276 | -4.8908E-02 | 1.0424E-01 | -8.4639E-02 | 3.5185E-02 | -8.1139E-03 | 9.9552E-04 | -5.0952E-05 |
| 4 | -48.192 | -2.3973E-02 | 1.1157E-01 | -8.5009E-02 | 2.3782E-02 | -2.1216E-04 | -1.0584E-03 | 1.4245E-04 |
| 5 | 25.761 | 1.4715E-01 | -3.8678E-01 | 7.5848E-01 | -7.649E-01 | 4.0631E-01 | -1.0981E-01 | 1.1993E-02 |
| 6 | 8.5475 | 8.1353E-02 | -4.4011E-01 | 9.5465E-01 | -1.0261E+00 | 5.7965E-01 | -1.6583E-01 | 1.899E-02 |
| 7 | 18.668 | -5.4431E-02 | 5.9959E-02 | 1.6415E-01 | -3.9746E-01 | 3.2123E-01 | -1.1418E-01 | 1.4912E-02 |
| 8 | 36.503 | -2.5223E-01 | 7.1721E-01 | -9.6372E-01 | 6.8611E-01 | -2.6629E-01 | 5.1417E-02 | -3.8397E-03 |
| 9 | -99 | -1.8854E-01 | 6.4059E-01 | -9.6017E-01 | 7.9414E-01 | -3.7614E-01 | 9.4925E-02 | -9.904E-03 |
| 10 | -18.572 | -6.8027E-02 | 1.8202E-01 | -2.406E-01 | 1.8266E-01 | -7.8682E-02 | 1.7836E-02 | -1.6583E-03 |
| 11 | -3.656 | -6.7956E-02 | 1.0103E-01 | -1.2335E-01 | 9.3423E-02 | -4.038E-02 | 9.1829E-03 | -8.5745E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.01 | mm | 0.048 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 32.2 | mm | 0.258 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.98 | mm | 0.0558 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.41 | mm | 0.0673 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
