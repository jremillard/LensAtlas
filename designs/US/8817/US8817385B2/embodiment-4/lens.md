# Miniature camera lens, 5 elements, 3.51 mm, f/2.35

- lens: US8817385B2/embodiment-4
- source: US8817385B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 2.35
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.51 mm at f/2.35, with a
half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.343 | 0.569 | 1.53 / 55.8 | element 1, asphere |
| 2 | 16.67 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 2.592 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.291 | 0.315 | air | asphere |
| 6 | -23.529 | 0.709 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.898 | 0.07 | air | asphere |
| 8 | -0.65 | 0.268 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.889 | 0.481 | air | asphere |
| 10 | -3.26 | 0.559 | 1.53 / 55.8 | element 5, asphere |
| 11 | 2.561 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.43938 | -2.2108E-02 | 1.3926E-01 | -5.3941E-01 | 1.1985E+00 | -1.2725E+00 | 5.654E-01 | 0 |
| 2 | -4.1491 | -6.2253E-02 | 2.582E-01 | -9.8176E-02 | -4.1454E-01 | 3.7577E-01 | 1.3727E-01 | 0 |
| 4 | 2.8248 | -3.4621E-01 | 6.0785E-01 | -1.0654E+00 | 7.6189E-01 | 6.8276E-02 | -9.9371E-01 | 0 |
| 5 | -0.40068 | -2.2116E-01 | 5.0214E-01 | -5.5689E-01 | 1.6188E-01 | 5.9894E-01 | -8.1245E-01 | 0 |
| 6 | -1 | -6.2012E-02 | -6.4822E-02 | 3.8181E-01 | -2.2094E-01 | -1.3349E+00 | 3.1465E+00 | -1.9301E+00 |
| 7 | -0.24347 | 4.9483E-01 | -7.3728E-02 | -1.033E-01 | 1.6465E-01 | -5.0452E-01 | 1.5453E-01 | 2.3884E-01 |
| 8 | -1.8842 | 5.1531E-01 | -5.9423E-01 | 7.1729E-01 | -8.4911E-01 | 1.7205E-01 | 2.6424E-01 | -1.4581E-01 |
| 9 | -1.3842 | 3.439E-01 | -3.7925E-01 | 1.8304E-01 | 7.4322E-02 | -7.4502E-02 | -4.921E-02 | 3.0015E-02 |
| 10 | -30 | -2.5532E-01 | 1.0374E-01 | -6.6657E-02 | -9.3439E-03 | 3.406E-02 | -1.9259E-02 | 3.467E-03 |
| 11 | -18.809 | -1.0789E-01 | 4.3912E-02 | -2.3616E-02 | 7.0397E-03 | -1.0756E-03 | -2.345E-05 | 2.6831E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.74 | mm | 0.0139 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.79 | mm | 0.0543 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.62 | mm | 0.021 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
