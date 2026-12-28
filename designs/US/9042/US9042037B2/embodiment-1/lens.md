# Miniature camera lens, 4 elements, 2.08 mm, f/2.3

- lens: US9042037B2/embodiment-1
- source: US9042037B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.08
- f_number: 2.3
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.08 mm at f/2.3, with a half field
of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.021 | air | stop |
| 2 | 1.56 | 0.423 | 1.535 / 55.7 | element 1, asphere |
| 3 | -100 | 0.242 | air | asphere |
| 4 | 9.197 | 0.276 | 1.633 / 23.4 | element 2, asphere |
| 5 | -100 | 0.113 | air | asphere |
| 6 | -1.025 | 0.735 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.503 | 0.132 | air | asphere |
| 8 | 2.874 | 0.379 | 1.65 / 21.4 | element 4, asphere |
| 9 | 0.583 | 0.5 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.0886 | 2.7641E-02 | -2.4589E-01 | -5.4222E-01 | 6.5497E-01 | -3.6288E+00 | -3.6273E+00 | -4.8162E+01 |
| 3 | 99 | -4.0065E-01 | -5.3267E-01 | -3.0924E-01 | -1.9789E-01 | -5.5764E-01 | -2.3439E+00 | -1.0299E+01 |
| 4 | -99 | -4.78E-01 | -1.8365E+00 | -1.1381E+00 | 7.5391E+00 | -7.1168E+00 | 7.518E-01 | 7.3993E+00 |
| 5 | 99 | 5.1143E-01 | -2.2307E+00 | 2.3349E+00 | 2.0711E-01 | -1.2892E+00 | -3.6737E-01 | 1.7809E-02 |
| 6 | -1.5651 | 9.9174E-01 | -9.3559E-01 | -1.4095E+00 | 3.7084E+00 | -2.1111E+00 | -2.853E-01 | -2.8626E-01 |
| 7 | -2.6807 | -9.0714E-02 | -3.9532E-01 | 4.9171E-01 | -1.1429E-01 | 6.9326E-02 | -3.0348E-02 | 2.4055E-02 |
| 8 | -17.745 | 7.4946E-02 | -8.329E-01 | 1.1468E+00 | -8.508E-01 | 3.4089E-01 | -7.7688E-02 | 5.8719E-03 |
| 9 | -5.5301 | -1.0551E-01 | -6.0013E-02 | 1.2154E-01 | -9.3674E-02 | 3.9409E-02 | -9.3204E-03 | 9.7139E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.08 | mm | 0.00832 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.32 | mm | 0.107 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.24 | mm | 0.00992 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
