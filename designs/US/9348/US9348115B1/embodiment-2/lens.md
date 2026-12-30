# Wide-angle lens, 5 elements, 1.35 mm, f/2.2

- lens: US9348115B1/embodiment-2
- source: US9348115B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.35
- f_number: 2.2
- half_field_deg: 89.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic terminal". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.35 mm at f/2.2, with a half field of 89.5 degrees.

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
- Half field: 89.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -100 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.939 | 1.089 | air | asphere |
| 3 | -4.254 | 2.936 | 1.714 / 38.9 | element 2, asphere |
| 4 | -2.856 | -0.05 | air | asphere |
| 5 | infinity | 0.599 | air | stop |
| 6 | 6.111 | 1.226 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.377 | 0.501 | air | asphere |
| 8 | -1.099 | 0.45 | 1.65 / 21.5 | element 4, asphere |
| 9 | 7.755 | 0.075 | air | asphere |
| 10 | 3.215 | 1.184 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.369 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.1 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 3.9066E-03 | -1.5529E-04 | 2.1172E-07 | 0 | 0 | 0 |
| 2 | -0.80589 | -3.7492E-02 | 2.0396E-02 | -5.4135E-03 | 1.0659E-03 | 0 | 0 |
| 3 | 0.36697 | -3.4525E-02 | 2.9064E-02 | -1.3173E-02 | 2.9359E-03 | 2.394E-05 | -8.4204E-05 |
| 4 | 7.1427 | 8.0776E-02 | 3.7931E-02 | -1.4899E-01 | 5.3167E-01 | -7.3791E-01 | 4.142E-01 |
| 6 | 12.81 | 3.1306E-02 | -2.7695E-02 | -9.2393E-03 | 1.7239E-02 | -4.655E-03 | 0 |
| 7 | -0.39489 | 9.1365E-02 | -3.2997E-02 | 6.4902E-03 | -2.8234E-03 | 3.0083E-03 | 0 |
| 8 | -0.71228 | 2.0801E-01 | -6.1516E-02 | -7.5331E-03 | 9.2596E-03 | -2.1497E-17 | 0 |
| 9 | 22.002 | -3.3954E-02 | 4.2078E-02 | -1.4912E-02 | 3.5871E-04 | -1.9898E-17 | 0 |
| 10 | -14.443 | -2.5009E-02 | 1.5052E-02 | -6.844E-03 | 5.5215E-03 | -1.9265E-03 | 2.0561E-04 |
| 11 | -4.1933 | -4.7133E-02 | 7.014E-02 | -5.016E-02 | 1.7069E-02 | -2.3154E-03 | 1.3979E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.35 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.49 | mm | 0.0279 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.49 | mm | 0.0519 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.45 | mm | 0.0116 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.97 | mm | 0.0158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A10, A12, A14 of surfaces 1, 2,
  3, 7, 9, 10, 11 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field.
