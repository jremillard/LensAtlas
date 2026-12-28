# Camera lens, 5 elements, 11.3 mm, f/2.95

- lens: US10310230B2/embodiment-9
- source: US10310230B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.3
- f_number: 2.95
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.3 mm at f/2.95, with a half field of 14.5 degrees.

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
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.33 | air | stop |
| 2 | 3.857 | 1.8 | 1.545 / 56.1 | element 1, asphere |
| 3 | -6.959 | 0.125 | air | asphere |
| 4 | -3.723 | 0.431 | 1.614 / 26 | element 2, asphere |
| 5 | 13.941 | 0.598 | air | asphere |
| 6 | 3.719 | 1.079 | 1.614 / 26 | element 3, asphere |
| 7 | 3.556 | 0.076 | air | asphere |
| 8 | 4.029 | 1.677 | 1.661 / 20.3 | element 4, asphere |
| 9 | 5.926 | 0.764 | air | asphere |
| 10 | 11.277 | 0.528 | 1.566 / 37.4 | element 5, asphere |
| 11 | 5.828 | 0.05 | air | asphere |
| 12 | infinity | 1.21 | air |  |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 2.712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.61874 | -2.2706E-03 | 3.3389E-04 | -3.1003E-04 | 3.6329E-05 | -5.365E-06 | 0 | 0 |
| 3 | -1.7051 | 5.1709E-03 | 8.254E-03 | -1.3536E-02 | 6.6084E-03 | -1.4578E-03 | 1.2285E-04 | 0 |
| 4 | -0.98681 | 3.4599E-02 | -1.1548E-02 | 8.9157E-04 | 5.8151E-04 | 2.1689E-04 | -1.7507E-04 | 2.4566E-05 |
| 5 | -38.404 | -7.5274E-03 | -1.1287E-02 | 1.7131E-02 | -9.9371E-03 | 3.8437E-03 | -8.7614E-04 | 8.2591E-05 |
| 6 | -5.6184 | -3.828E-02 | 3.1215E-03 | 6.6552E-03 | -1.7453E-03 | 8.3843E-05 | 9.4689E-06 | 0 |
| 7 | 0.74652 | -8.4431E-02 | 9.6087E-02 | -6.4819E-02 | 2.4631E-02 | -4.5747E-03 | 3.2142E-04 | 0 |
| 8 | 1.8031 | -4.3242E-02 | 8.4075E-02 | -6.361E-02 | 2.4084E-02 | -4.6116E-03 | 3.528E-04 | 0 |
| 9 | 8.2403 | 2.389E-03 | 2.2896E-02 | -1.4462E-02 | 3.9527E-03 | -5.5481E-04 | 5.0639E-05 | 0 |
| 10 | 11.034 | -8.0581E-02 | 3.1185E-02 | -9.5859E-03 | 1.1679E-03 | 3.9814E-05 | 0 | 0 |
| 11 | -4.043 | -7.2555E-02 | 2.5699E-02 | -8.7997E-03 | 1.7197E-03 | -1.5456E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.3 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.84 | mm | 0.0387 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 87.13 | mm | 0.697 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.1 | mm | 0.113 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.09 | mm | 0.177 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
