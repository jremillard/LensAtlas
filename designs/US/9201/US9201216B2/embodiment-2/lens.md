# Miniature camera lens, 6 elements, 3.63 mm, f/2

- lens: US9201216B2/embodiment-2
- source: US9201216B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 2
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.63 mm at f/2, with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.148 | 0.287 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.639 | 0.34 | air | asphere |
| 3 | infinity | -0.245 | air | stop |
| 4 | 1.192 | 0.468 | 1.544 / 55.9 | element 2, asphere |
| 5 | 5.425 | 0.05 | air | asphere |
| 6 | 4.115 | 0.24 | 1.65 / 21.4 | element 3, asphere |
| 7 | 2.255 | 0.274 | air | asphere |
| 8 | 7.921 | 0.319 | 1.544 / 55.9 | element 4, asphere |
| 9 | -15.241 | 0.46 | air | asphere |
| 10 | -3.291 | 0.358 | 1.65 / 21.4 | element 5, asphere |
| 11 | -5.351 | 0.219 | air | asphere |
| 12 | 1.687 | 0.875 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.368 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.255 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.698 | -5.473E-02 | 5.1021E-02 | -1.2823E-01 | 1.4424E-01 | -7.3729E-02 | 1.5148E-02 | 0 |
| 2 | -7.8065 | -1.7616E-01 | -1.5742E-02 | 1.0233E-01 | -5.5386E-03 | -5.2E-02 | 2.2203E-02 | 0 |
| 4 | -3.525 | 5.0297E-02 | -3.8843E-02 | -5.4938E-02 | 1.3055E-01 | -1.0549E-01 | 7.3346E-03 | 0 |
| 5 | 5 | 4.4225E-02 | 1.464E-01 | -7.0729E-01 | 9.058E-04 | 1.0475E+00 | -6.0565E-01 | 0 |
| 6 | 5 | -1.6348E-01 | 3.1091E-01 | -4.172E-01 | -3.981E-01 | 1.2511E+00 | -6.2335E-01 | 0 |
| 7 | -7.3303 | -9.3348E-02 | 3.0035E-01 | -6.192E-01 | 1.1232E+00 | -1.0794E+00 | 4.2552E-01 | 0 |
| 8 | -9.1403 | -4.9791E-02 | -1.3533E-01 | 3.086E-01 | -4.0466E-01 | 2.3961E-02 | 4.8765E-01 | -3.2062E-01 |
| 9 | -3.0046 | 9.5233E-03 | -2.461E-01 | 4.7776E-01 | -6.7492E-01 | 4.9211E-01 | -1.1429E-01 | 0 |
| 10 | 2.4239 | 6.7444E-02 | -2.9814E-01 | 9.5903E-01 | -2.499E+00 | 3.362E+00 | -2.3376E+00 | 6.4736E-01 |
| 11 | 5 | -2.7326E-01 | 7.2487E-01 | -1.2251E+00 | 1.2145E+00 | -7.2531E-01 | 2.3476E-01 | -3.0836E-02 |
| 12 | -20 | -1.277E-01 | 5.5233E-02 | -1.347E-02 | 1.1303E-03 | 3.015E-04 | -8.0164E-05 | 5.4761E-06 |
| 13 | -5.854 | -6.1824E-02 | 2.1945E-02 | -6.2072E-03 | 1.0966E-03 | -1.1725E-04 | 5.4524E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.84 | mm | 0.127 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.7 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.09 | mm | 0.0647 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.63 | mm | 0.077 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.13 | mm | 0.113 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -307.39 | mm | 2.46 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
