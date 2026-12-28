# Wide-angle lens, 4 elements, 1.28 mm, f/2.3

- lens: US9798105B2/embodiment-7
- source: US9798105B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.28
- f_number: 2.3
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 1.28 mm at f/2.3, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.909 | 1.427 | 1.544 / 56 | element 1, asphere |
| 2 | 2.969 | 1.2 | air | asphere |
| 3 | -97.794 | 2.03 | 1.66 / 20.4 | element 2, asphere |
| 4 | 66.667 | 0.113 | air | asphere |
| 5 | infinity | 0.061 | air | stop |
| 6 | 1.496 | 1.302 | 1.544 / 56 | element 3, asphere |
| 7 | -0.979 | 0.05 | air | asphere |
| 8 | -7.382 | 0.518 | 1.634 / 23.8 | element 4, asphere |
| 9 | 1.806 | 0.2 | air | asphere |
| 10 | infinity | 0.42 | 1.517 / 64.2 |  |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 0.6 | 1.517 / 64.2 |  |
| 13 | infinity | 0.781 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -19.6 | 6.1328E-03 | -2.4398E-04 | 4.4748E-06 | 1.8052E-09 |
| 2 | -15.654 | 1.4001E-01 | -5.5801E-02 | 2.2855E-02 | 0 |
| 3 | -50 | -6.8074E-02 | 3.4227E-02 | -2.7197E-02 | 7.8201E-03 |
| 4 | -50 | -1.894E-01 | 3.2973E-01 | -4.6041E-01 | 3.756E-01 |
| 6 | -5.0318 | -5.936E-02 | 1.4088E-01 | -2.425E-01 | 0 |
| 7 | -1.7726 | 1.0376E-01 | -3.5461E-01 | 2.5767E-01 | -1.0358E-01 |
| 8 | 45.007 | -1.1807E-01 | 2.0212E-02 | -3.0734E-01 | 2.4787E-01 |
| 9 | -11.637 | -7.1008E-02 | 4.6189E-02 | -4.1066E-02 | 1.8282E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.28 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.49 | mm | 0.0199 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -59.77 | mm | 0.478 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.34 | mm | 0.0107 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.24 | mm | 0.0179 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
