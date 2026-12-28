# Camera lens, 6 elements, 10.2 mm, f/2.31

- lens: US11137577B2/embodiment-10
- source: US11137577B2
- example: Embodiment 10, TABLE-US-00036 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.2
- f_number: 2.31
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 10.2 mm at f/2.31, with a half field of 14.5 degrees.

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
| 1 | infinity | -0.885 | air | stop |
| 2 | 2.902 | 2.203 | 1.545 / 56.1 | element 1, asphere |
| 3 | 234.227 | 0.307 | air | asphere |
| 4 | -6.105 | 0.2 | 1.614 / 26 | element 2, asphere |
| 5 | 3.196 | 0.049 | air | asphere |
| 6 | 2.247 | 0.723 | 1.544 / 56 | element 3, asphere |
| 7 | 11.051 | 0.569 | air | asphere |
| 8 | -8.334 | 0.2 | 1.614 / 26 | element 4, asphere |
| 9 | 4.082 | 0.047 | air | asphere |
| 10 | 3.495 | 0.552 | 1.669 / 19.4 | element 5, asphere |
| 11 | -14.234 | 1 | air | asphere |
| 12 | -29.351 | 0.277 | 1.544 / 56 | element 6, asphere |
| 13 | 7.805 | 0.497 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 2.693 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.065457 | -2.7932E-03 | 1.5508E-03 | -1.1827E-03 | 4.2837E-04 | -9.0772E-05 | 9.0328E-06 | -2.9253E-07 |
| 3 | -99 | -2.6651E-03 | 2.5605E-02 | -3.7738E-02 | 2.2575E-02 | -7.1068E-03 | 1.1783E-03 | -8.0272E-05 |
| 4 | -29.767 | 1.2516E-01 | -1.0158E-01 | 1.4283E-02 | 1.9753E-02 | -1.1896E-02 | 2.8052E-03 | -2.5312E-04 |
| 5 | 3.0878 | 1.389E-01 | -1.2726E-01 | 3.0025E-02 | 2.0731E-02 | -2.7892E-02 | 1.3205E-02 | -2.2565E-03 |
| 6 | 0.94696 | -3.0618E-03 | -2.7353E-02 | 3.5943E-02 | -2.3662E-02 | -3.8847E-03 | 7.43E-03 | -1.6789E-03 |
| 7 | 27.796 | 2.2288E-02 | -2.9747E-02 | 2.1578E-02 | -1.7408E-03 | -1.1561E-02 | 6.728E-03 | -1.1776E-03 |
| 8 | 19.668 | 9.7867E-02 | -1.8748E-01 | 1.1902E-01 | -6.2671E-02 | 2.5213E-02 | -7.2343E-03 | 1.0223E-03 |
| 9 | -60.114 | 1.1997E-01 | -1.9159E-01 | 1.2821E-01 | -8.8283E-02 | 4.4044E-02 | -1.1491E-02 | 1.165E-03 |
| 10 | -6.4086 | -5.9643E-02 | 1.3543E-01 | -1.3816E-01 | 1.0136E-01 | -4.9706E-02 | 1.3677E-02 | -1.532E-03 |
| 11 | -5.1751 | -3.957E-02 | 8.3693E-02 | -1.1742E-01 | 1.5629E-01 | -1.0451E-01 | 3.2296E-02 | -3.7043E-03 |
| 12 | -0.50564 | -1.955E-01 | 7.9606E-02 | -3.1623E-02 | 6.6768E-03 | -1.4001E-03 | 0 | 0 |
| 13 | -82.347 | -1.5427E-01 | 7.3077E-02 | -2.9065E-02 | 6.2374E-03 | -6.2507E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.2 | mm | 0.051 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.37 | mm | 0.043 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.39 | mm | 0.0271 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.04 | mm | 0.0403 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.44 | mm | 0.0355 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.25 | mm | 0.034 | printed | TABLE-US-00036 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.3 | mm | 0.0904 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
