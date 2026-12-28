# Miniature camera lens, 5 elements, 9 mm, f/2.25

- lens: US10545315B2/embodiment-9
- source: US10545315B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 2.25
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9 mm at f/2.25, with a half field of 15.6 degrees.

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
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.807 | air | stop |
| 2 | 2.738 | 1.284 | 1.511 / 56.8 | element 1, asphere |
| 3 | -8.518 | 0.306 | air | asphere |
| 4 | -2.918 | 1 | 1.634 / 23.8 | element 2, asphere |
| 5 | -18.868 | 0.394 | air | asphere |
| 6 | 4.429 | 1.508 | 1.66 / 20.4 | element 3, asphere |
| 7 | 134.307 | 0.34 | air | asphere |
| 8 | -3.054 | 0.469 | 1.65 / 21.5 | element 4, asphere |
| 9 | -8.371 | 0.76 | air | asphere |
| 10 | -7.692 | 0.656 | 1.559 / 40.4 | element 5, asphere |
| 11 | -89.593 | 1.41 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.882 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.18406 | -2.6161E-03 | 1.0647E-04 | -4.7111E-04 | 1.9887E-04 | -4.3517E-05 | 2.2783E-06 | 0 |
| 3 | -36.574 | 1.1277E-02 | -4.0369E-03 | 1.7179E-03 | -6.0016E-04 | 8.4118E-05 | -2.4799E-06 | 0 |
| 4 | 0.62547 | 7.7195E-02 | -2.6627E-02 | 9.9047E-03 | -2.6124E-03 | 3.9878E-04 | -2.1904E-05 | 0 |
| 5 | -16.772 | 5.7841E-02 | -2.3758E-02 | 9.9296E-03 | -3.0119E-03 | 5.8673E-04 | -5.1416E-05 | 0 |
| 6 | -3.1624 | -9.3268E-04 | -9.1633E-03 | 4.2294E-03 | -8.9168E-04 | 8.6734E-05 | -8.129E-06 | 0 |
| 7 | -65.735 | -5.0116E-02 | 4.9886E-03 | 6.3177E-03 | -3.6171E-03 | 7.6489E-04 | -6.1604E-05 | 0 |
| 8 | -26.005 | -2.8978E-03 | 6.114E-02 | -8.3143E-02 | 5.732E-02 | -2.3824E-02 | 5.4925E-03 | -5.3732E-04 |
| 9 | 2.2654 | 1.5384E-01 | -2.2486E-02 | -1.3624E-02 | 7.8498E-03 | -2.8277E-03 | 9.8286E-04 | -1.6156E-04 |
| 10 | -97.075 | -2.4496E-02 | 3.6873E-02 | -6.7218E-02 | 6.2703E-02 | -3.2703E-02 | 8.8816E-03 | -9.8464E-04 |
| 11 | 12.138 | -2.1601E-02 | 1.0481E-02 | -1.7885E-02 | 1.3157E-02 | -5.2381E-03 | 1.0679E-03 | -8.8984E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.22 | mm | 0.0338 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.58 | mm | 0.0446 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.91 | mm | 0.0553 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.66 | mm | 0.0613 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.11 | mm | 0.121 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
