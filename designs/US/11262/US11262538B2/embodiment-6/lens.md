# Wide-angle lens, 7 elements, 0.95 mm, f/2

- lens: US11262538B2/embodiment-6
- source: US11262538B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.95
- f_number: 2
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing unit and electronic device". It has 7 elements and 10 aspheric surfaces. The focal
length is 0.95 mm at f/2, with a half field of 105 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.453 | 1.01 | 1.904 / 31.4 | element 1 |
| 2 | 3.221 | 1.598 | air |  |
| 3 | 4.529 | 0.6 | 1.544 / 56 | element 2, asphere |
| 4 | 1.145 | 1.672 | air | asphere |
| 5 | -2.366 | 0.6 | 1.544 / 56 | element 3, asphere |
| 6 | 3.552 | 0.04 | air | asphere |
| 7 | 1.642 | 1.447 | 1.639 / 23.5 | element 4, asphere |
| 8 | -2.451 | 0.35 | air | asphere |
| 9 | infinity | 0.12 | air | stop |
| 10 | 5.415 | 0.608 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.676 | 0.03 | 1.485 / 53.2 | element 6, asphere |
| 12 | 0.594 | 2.482 | 1.544 / 56 | element 7, asphere |
| 13 | -1.759 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.658 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -90 | 2.5756E-03 | 1.6755E-04 | 5.0043E-06 | 0 |
| 4 | -3.8376 | 8.6193E-02 | -3.2543E-02 | 7.0724E-03 | 0 |
| 5 | -2.3663 | -9.0587E-02 | 3.6234E-02 | -4.6702E-03 | 0 |
| 6 | 0.71968 | -1.2485E-01 | 3.3453E-02 | -2.2316E-03 | 0 |
| 7 | -2.447 | -1.1196E-02 | 9.572E-03 | -3.2405E-03 | 0 |
| 8 | -0.0039388 | 1.2149E-01 | -5.371E-02 | 8.5247E-03 | 0 |
| 10 | -8.4816 | 9.2814E-02 | -1.24E-01 | 3.3452E-02 | 2.3761E-02 |
| 11 | -1.0968 | 1.5131E-01 | -3.4859E-01 | 1.6334E-01 | -1.9811E-02 |
| 12 | -2.138 | 5.4021E-01 | -6.2414E-01 | 2.3638E-01 | -2.279E-02 |
| 13 | -1.1047 | 1.473E-02 | -3.264E-04 | -5.0326E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.52 | mm | 0.0442 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.52 | mm | 0.0202 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.27 | mm | 0.0102 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
