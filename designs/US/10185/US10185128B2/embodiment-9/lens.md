# Miniature camera lens, 5 elements, 3.44 mm, f/2.25

- lens: US10185128B2/embodiment-9
- source: US10185128B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.44
- f_number: 2.25
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.44 mm at f/2.25, with a half field of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.55 | 0.517 | 1.545 / 56 | element 1, asphere |
| 2 | -56.866 | -0.03 | air | asphere |
| 3 | infinity | 0.065 | air | stop |
| 4 | 83.423 | 0.21 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.734 | 0.453 | air | asphere |
| 6 | 86.41 | 0.21 | 1.671 / 19.3 | element 3, asphere |
| 7 | 6.715 | 0.197 | air | asphere |
| 8 | -5.426 | 1.035 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.791 | 0.046 | air | asphere |
| 10 | 54.423 | 0.541 | 1.515 / 56.5 | element 5, asphere |
| 11 | 0.793 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.644 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.1773 | 1.3976E-01 | -5.3487E-02 | -3.0611E-01 | 6.814E-01 | -9.547E-01 | 5.0238E-01 | 0 |
| 2 | 9.6813 | -2.5804E-01 | 7.6348E-01 | -1.8265E+00 | 2.935E+00 | -3.0259E+00 | 1.5328E+00 | 0 |
| 4 | 90 | -2.1058E-01 | 1.0295E+00 | -2.0638E+00 | 2.772E+00 | -1.7692E+00 | 4.5884E-01 | 0 |
| 5 | -8.8319 | -4.1475E-02 | 3.8982E-01 | -8.7188E-01 | 1.2095E+00 | -9.5614E-01 | 2.942E-01 | 0 |
| 6 | 0 | -3.823E-01 | -5.8296E-01 | 3.1442E+00 | -8.9637E+00 | 1.1836E+01 | -6.2151E+00 | 0 |
| 7 | -22.054 | -2.6597E-01 | -5.0979E-01 | 2.1256E+00 | -4.3139E+00 | 5.0471E+00 | -3.0789E+00 | 7.8181E-01 |
| 8 | -31.417 | 5.383E-02 | -4.4465E-01 | 6.8017E-01 | -3.8557E-01 | 3.9873E-02 | 4.0479E-02 | -1.1585E-02 |
| 9 | -4.2951 | -2.1492E-01 | 1.7704E-01 | -2.249E-01 | 2.2529E-01 | -1.1196E-01 | 2.7448E-02 | -2.7742E-03 |
| 10 | -1 | -1.3369E-01 | -1.6016E-01 | 2.7875E-01 | -1.7897E-01 | 5.9285E-02 | -9.9092E-03 | 6.5574E-04 |
| 11 | -5.4135 | -1.1829E-01 | 5.7944E-02 | -2.0858E-02 | 4.9222E-03 | -7.5627E-04 | 6.7215E-05 | -2.5874E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.92 | mm | 0.0634 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.86 | mm | 0.0869 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.58 | mm | 0.0126 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.57 | mm | 0.0126 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
