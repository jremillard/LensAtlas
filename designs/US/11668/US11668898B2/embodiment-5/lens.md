# Wide-angle lens, 5 elements, 3.17 mm, f/2.23

- lens: US11668898B2/embodiment-5
- source: US11668898B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.17
- f_number: 2.23
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.17 mm at f/2.23, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.12 | air | stop |
| 2 | 1.771 | 0.471 | 1.545 / 56.1 | element 1, asphere |
| 3 | 7.651 | 0.041 | air | asphere |
| 4 | infinity | 0.222 | air |  |
| 5 | -19.528 | 0.439 | 1.544 / 56 | element 2, asphere |
| 6 | -2.718 | 0.13 | air | asphere |
| 7 | -1.384 | 0.312 | 1.669 / 19.5 | element 3, asphere |
| 8 | -3.82 | 0.221 | air | asphere |
| 9 | 1.543 | 0.47 | 1.566 / 37.4 | element 4, asphere |
| 10 | 2.531 | 0.307 | air | asphere |
| 11 | 1.206 | 0.598 | 1.544 / 56 | element 5, asphere |
| 12 | 0.889 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.319 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.043 | -8.2875E-02 | 1.8449E-01 | -1.1666E+00 | 2.7635E+00 | -3.5755E+00 | 1.5269E+00 | 0 |
| 3 | -82.178 | -1.1609E-01 | 7.862E-02 | -1.0651E+00 | 2.3038E+00 | -2.9928E+00 | 1.5259E+00 | 0 |
| 5 | 90 | -1.3911E-01 | -4.4293E-01 | 1.1504E+00 | -3.1015E+00 | 3.3104E+00 | -1.0638E+00 | 0 |
| 6 | -59.775 | -5.3669E-01 | 4.5487E-01 | -5.4229E-01 | 7.1698E-01 | -6.2318E-01 | 1.6791E-01 | 0 |
| 7 | -1.5584 | -3.4321E-01 | -6.8192E-02 | 1.6737E+00 | -2.5706E+00 | 1.6437E+00 | -4.6547E-01 | 4.5857E-02 |
| 8 | 1.96 | -4.3131E-01 | 5.2598E-01 | -2.6034E-01 | 1.1234E-01 | -1.2091E-01 | 8.8967E-02 | -1.4529E-02 |
| 9 | -19.695 | 2.2401E-01 | -6.0383E-01 | 1.0607E+00 | -1.4469E+00 | 1.2888E+00 | -7.1641E-01 | 2.3624E-01 |
| 10 | -90 | 4.6367E-02 | 2.6253E-01 | -6.1048E-01 | 5.711E-01 | -3.0651E-01 | 9.9917E-02 | -1.9302E-02 |
| 11 | -10.703 | -3.453E-01 | 3.1209E-01 | -1.6294E-01 | 4.6307E-03 | 3.6748E-02 | -1.784E-02 | 3.843E-03 |
| 12 | -5.1616 | -1.6423E-01 | 1.2396E-01 | -7.3084E-02 | 2.7579E-02 | -6.6814E-03 | 1.0679E-03 | -1.123E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -4.1773E-02 | 3.0243E-03 |
| 10 | 2.0148E-03 | -8.7071E-05 |
| 11 | -4.0515E-04 | 1.6958E-05 |
| 12 | 7.1505E-06 | -2.0731E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.17 | mm | 0.0127 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.11 | mm | 0.0329 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.75 | mm | 0.046 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.96 | mm | 0.0477 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.54 | mm | 0.148 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
