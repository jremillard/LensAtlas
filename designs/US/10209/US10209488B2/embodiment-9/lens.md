# Wide-angle lens, 5 elements, 2.07 mm, f/2.19

- lens: US10209488B2/embodiment-9
- source: US10209488B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.07
- f_number: 2.19
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.07 mm at f/2.19, with a half field of 55 degrees.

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
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.635 | 0.252 | 1.545 / 56 | element 1, asphere |
| 2 | -2.546 | 0.778 | air | asphere |
| 3 | infinity | 0.038 | air | stop |
| 4 | 18.489 | 0.698 | 1.544 / 56 | element 2, asphere |
| 5 | -1.156 | 0.025 | air | asphere |
| 6 | 2.392 | 0.2 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.345 | 0.445 | air | asphere |
| 8 | -2.64 | 0.798 | 1.544 / 56 | element 4, asphere |
| 9 | -0.88 | 0.161 | air | asphere |
| 10 | 2.66 | 0.58 | 1.614 / 26 | element 5, asphere |
| 11 | 0.75 | 0.5 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.032 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.19903 | 2.0082E-01 | -1.4005E-01 | 1.0764E-01 | -5.2248E-02 | 1.4402E-02 | -1.6227E-03 | 0 |
| 2 | 1.8187 | 2.5887E-01 | -2.125E-01 | 2.293E-01 | -1.5118E-01 | 5.7291E-02 | -8.3767E-03 | 0 |
| 4 | -36.893 | -1.1692E-01 | -2.6908E-01 | 1.2476E+00 | -7.4049E+00 | 1.2327E+01 | 0 | 0 |
| 5 | -0.67884 | -1.5269E-02 | -3.5555E-01 | 1.6149E+00 | -3.6707E+00 | 2.451E+00 | 0 | 0 |
| 6 | 2.0211 | -3.9999E-01 | 4.1917E-01 | -2.0204E-03 | -8.1785E-01 | 9.1476E-01 | -3.0511E-01 | 0 |
| 7 | -1.3735 | -3.7966E-01 | 5.1898E-01 | -4.3704E-01 | 1.5925E-01 | 1.2679E-02 | -1.5977E-02 | 0 |
| 8 | -2.5535 | 1.0684E-01 | -3.3633E-01 | 7.5102E-01 | -7.7659E-01 | 4.3851E-01 | -1.3296E-01 | 1.6935E-02 |
| 9 | -1.2908 | 1.6487E-03 | 1.3871E-01 | -4.3119E-01 | 5.9103E-01 | -3.4624E-01 | 9.192E-02 | -9.1819E-03 |
| 10 | -90 | -2.1323E-01 | 4.7964E-02 | 6.4762E-02 | -6.5007E-02 | 2.6614E-02 | -5.1711E-03 | 3.88E-04 |
| 11 | -5.1562 | -1.1033E-01 | 6.2955E-02 | -2.3226E-02 | 5.369E-03 | -7.6353E-04 | 6.1E-05 | -2.1025E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.07 | mm | 0.00828 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 69.1 | mm | 0.553 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.03 | mm | 0.0162 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.04 | mm | 0.0403 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.09 | mm | 0.0167 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.92 | mm | 0.0154 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
