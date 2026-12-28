# Wide-angle lens, 7 elements, 1.44 mm, f/2.6

- lens: US9823445B2/embodiment-4
- source: US9823445B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.44
- f_number: 2.6
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing unit and electronic device". It has 7 elements and 12 aspheric surfaces. The focal
length is 1.44 mm at f/2.6, with a half field of 70 degrees.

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
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -153.397 | 1.794 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.902 | 1.795 | air | asphere |
| 3 | -12.473 | 0.604 | 1.583 / 30.2 | element 2, asphere |
| 4 | 1.578 | 0.976 | air | asphere |
| 5 | -2.646 | 0.608 | 1.544 / 55.9 | element 3, asphere |
| 6 | -30.705 | 0.051 | air | asphere |
| 7 | 2.542 | 0.9 | 1.583 / 30.2 | element 4, asphere |
| 8 | -3.481 | 0.667 | air | asphere |
| 9 | infinity | 0.082 | air | stop |
| 10 | 2.437 | 1.102 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.598 | 0.01 | 1.514 / 38.8 | element 6, asphere |
| 12 | 0.556 | 2.496 | 1.544 / 55.9 | element 7, asphere |
| 13 | -2.485 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.896 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 21.3 | -5.3702E-05 | -4.8497E-07 | -3.7403E-09 | 0 | 0 |
| 2 | -0.06408 | 6.1866E-03 | -1.3596E-03 | 4.2334E-05 | 0 | 0 |
| 3 | -7.0777 | 1.6477E-02 | -4.2308E-03 | 6.4613E-04 | -4.1568E-05 | 0 |
| 4 | 0.21377 | -1.5532E-01 | 1.4279E-01 | -1.1174E-01 | 3.1052E-02 | 0 |
| 5 | -6.9223 | -1.9696E-01 | 4.5184E-02 | 5.1805E-02 | -3.208E-02 | 0 |
| 6 | 77.932 | -8.2747E-02 | 5.2256E-02 | -2.0191E-02 | 2.5532E-03 | 0 |
| 7 | 0.05617 | 3.0584E-03 | -1.146E-02 | -1.0293E-03 | -1.6368E-03 | 0 |
| 8 | -21.137 | -4.9206E-02 | 4.6971E-02 | -3.2837E-02 | 5.7262E-03 | 0 |
| 10 | -0.75257 | -4.4744E-02 | 7.5785E-02 | -3.7565E-01 | 8.4748E-01 | -6.5916E-01 |
| 11 | -0.84736 | -3.0613E-01 | 2.9385E-01 | -1.322E-01 | -6.7252E-02 | 2.2056E-02 |
| 12 | -1.3887 | -6.8637E-01 | 3.1065E+00 | -4.8724E+00 | 3.3798E+00 | -8.8509E-01 |
| 13 | -12.986 | -3.0906E-02 | 2.7998E-04 | 1.6576E-02 | -8.8032E-03 | 9.5231E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.44 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.66 | mm | 0.0693 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.61 | mm | 0.0129 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.17 | mm | 0.00936 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -2.36527), `f_element4` (calculated 2.66674): the
  printed focal length of this 1.583/30.2 lens corresponds to an index of about 1.589; index and
  focal length disagree in the patent.
