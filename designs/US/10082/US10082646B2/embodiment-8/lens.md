# Wide-angle lens, 6 elements, 2.95 mm, f/2.08

- lens: US10082646B2/embodiment-8
- source: US10082646B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 2.08
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.95 mm at f/2.08, with a half field of 47 degrees.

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
- Half field: 47.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -122.923 | 0.27 | 1.545 / 56 | element 1, asphere |
| 2 | -2.636 | 0.021 | air | asphere |
| 3 | infinity | 0.079 | air | stop |
| 4 | -9.56 | 0.523 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.135 | 0.177 | air | asphere |
| 6 | 2.315 | 0.24 | 1.65 / 21.5 | element 3, asphere |
| 7 | 2.007 | 0.378 | air | asphere |
| 8 | -1.39 | 0.28 | 1.65 / 21.5 | element 4, asphere |
| 9 | -2.669 | 0.03 | air | asphere |
| 10 | -34.374 | 0.795 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.688 | 0.03 | air | asphere |
| 12 | 4.832 | 0.474 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.675 | 0.8 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.421 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 90 | -1.5397E-01 | -1.6559E-01 | 5.6988E-01 | -7.2005E-01 | 4.9544E-01 | -1.3695E-01 | 0 |
| 2 | -4.8977 | -5.7278E-02 | 1.2553E-02 | 4.9779E-02 | -2.0678E-02 | -1.2628E-02 | 3.4712E-02 | 0 |
| 4 | 73.161 | 1.7361E-01 | -2.4553E-01 | 8.2249E-01 | -2.6285E+00 | 4.2749E+00 | -3.881E+00 | 1.3784E+00 |
| 5 | 8.7121 | -1.7487E-01 | -5.8192E-02 | -8.4121E-03 | 7.8603E-01 | -2.3542E+00 | 2.5811E+00 | -1.0489E+00 |
| 6 | -56.516 | 1.253E-01 | -1.5973E+00 | 3.2717E+00 | -4.6417E+00 | 4.0116E+00 | -1.6284E+00 | 2.0761E-01 |
| 7 | -6.1356 | -6.6742E-03 | -4.8314E-01 | 9.6437E-01 | -1.0364E+00 | 7.118E-01 | -3.1001E-01 | 6.2861E-02 |
| 8 | -6.7306 | 4.5852E-02 | -5.2451E-01 | 1.1793E+00 | -9.2683E-01 | 2.0381E-01 | 7.6958E-02 | -3.2052E-02 |
| 9 | -75.34 | -2.8447E-01 | 7.2273E-01 | -1.54E+00 | 1.8989E+00 | -1.3606E+00 | 5.3986E-01 | -8.9862E-02 |
| 10 | 90 | -1.7413E-01 | 4.9341E-01 | -6.2134E-01 | 4.735E-01 | -2.1719E-01 | 5.4248E-02 | -5.6704E-03 |
| 11 | -3.4779 | -1.3156E-01 | -7.2956E-03 | 2.8647E-01 | -2.4884E-01 | 9.3384E-02 | -1.6934E-02 | 1.2142E-03 |
| 12 | -36.875 | -4.3081E-02 | 7.0393E-03 | -4.868E-03 | 3.7028E-04 | 6.2047E-04 | -1.6123E-04 | 1.1389E-05 |
| 13 | -5.053 | -5.1354E-02 | 1.4059E-02 | -2.7572E-03 | 9.7921E-05 | 5.7959E-05 | -9.8159E-06 | 4.841E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.96 | mm | 0.104 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -33.37 | mm | 0.267 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.88 | mm | 0.039 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.28 | mm | 0.0102 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
