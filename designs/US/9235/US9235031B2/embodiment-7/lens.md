# Wide-angle lens, 5 elements, 2.06 mm, f/2.4

- lens: US9235031B2/embodiment-7
- source: US9235031B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.06
- f_number: 2.4
- half_field_deg: 54.23
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Glory Science Co., Ltd. from the patent "Wide-angle image taking lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.06 mm at f/2.4, with a half field
of 54.23 degrees.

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
- Half field: 54.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.2707 | 0.29 | 1.544 / 56.5 | element 1, asphere |
| 2 | 2.6757 | 0.37 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 4.52 | 0.75 | 1.515 / 57 | element 2, asphere |
| 5 | -6.2701 | 0.05 | air | asphere |
| 6 | 7.0073 | 0.25 | 1.632 / 23 | element 3, asphere |
| 7 | 15.3487 | 0.18 | air | asphere |
| 8 | -3.5694 | 1.03 | 1.544 / 56.5 | element 4, asphere |
| 9 | -0.73 | 0.03 | air | asphere |
| 10 | 1.6247 | 0.44 | 1.632 / 23 | element 5, asphere |
| 11 | 0.6828 | 0.48 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 26.773 | 2.761E-01 | -1.5261E-01 | 1.2659E-01 | -1.4026E-02 | 4.8691E-02 | -5.6987E-03 |
| 2 | 4.3202 | 5.1701E-01 | -4.5839E-01 | 8.6106E-01 | 7.313E-01 | -5.4383E-02 | 6.3247E-05 |
| 4 | -13.068 | 1.4225E-02 | -1.518E-01 | -1.3669E-01 | -2.8433E-01 | 3.7777E-02 | -8.4197E-03 |
| 5 | 30 | -8.3353E-01 | 2.7154E-01 | 2.4168E-01 | -4.8354E-01 | -8.3793E-02 | -4.0316E-03 |
| 6 | -30 | -7.0053E-01 | -1.1456E-02 | -3.3526E-02 | 3.6172E-01 | 8.8045E-02 | -4.1894E-03 |
| 7 | 19.739 | -3.3739E-02 | -8.8719E-02 | 6.8602E-02 | -3.5839E-02 | 3.5326E-03 | 3.183E-03 |
| 8 | 10.006 | 1.2253E-02 | 2.4642E-01 | -1.8601E-01 | -2.1682E-01 | 3.4664E-01 | -1.4195E-01 |
| 9 | -2.8067 | -2.0022E-01 | 8.3505E-02 | -4.5008E-02 | 9.7107E-03 | 1.0935E-02 | -7.0892E-03 |
| 10 | -1.1289 | -1.9918E-01 | 4.3709E-02 | -1.1233E-02 | 1.0411E-03 | 2.6616E-05 | -4.3396E-06 |
| 11 | -3.3277 | -9.2273E-02 | 2.6556E-02 | -6.2148E-03 | 8.4943E-04 | -6.25E-05 | 1.3911E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.00824 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.4 | mm | 0.0832 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.23 | mm | 0.0418 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.16 | mm | 0.161 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.28 | mm | 0.0182 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
