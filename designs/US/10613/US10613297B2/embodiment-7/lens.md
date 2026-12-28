# Miniature camera lens, 6 elements, 4.21 mm, f/1.8

- lens: US10613297B2/embodiment-7
- source: US10613297B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 1.8
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.21 mm at f/1.8, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.321 | air | stop |
| 2 | 2.033 | 0.713 | 1.545 / 56.1 | element 1, asphere |
| 3 | 12.947 | 0.044 | air | asphere |
| 4 | infinity | 0.015 | air |  |
| 5 | 15.219 | 0.23 | 1.661 / 20.3 | element 2, asphere |
| 6 | 5.579 | 0.396 | air | asphere |
| 7 | 18.357 | 0.655 | 1.661 / 20.3 | element 3, asphere |
| 8 | 15.116 | 0.246 | air | asphere |
| 9 | -3.216 | 0.715 | 1.545 / 56.1 | element 4, asphere |
| 10 | -1.423 | 0.051 | air | asphere |
| 11 | 2.08 | 0.35 | 1.639 / 23.3 | element 5, asphere |
| 12 | 1.509 | 0.759 | air | asphere |
| 13 | 5.239 | 0.37 | 1.544 / 56 | element 6, asphere |
| 14 | 1.974 | 0.3 | air | asphere |
| 15 | infinity | 0.15 | 1.517 / 64.2 |  |
| 16 | infinity | 0.533 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.16091 | -2.6329E-03 | 6.5044E-03 | -1.9315E-02 | 1.6565E-02 | -8.2976E-03 | 0 | 0 |
| 3 | -84.598 | -1.1913E-01 | 1.3851E-01 | 1.457E-02 | -1.7326E-01 | 1.2357E-01 | -2.7894E-02 | 0 |
| 5 | 1.9411 | -1.7596E-01 | 2.9221E-01 | -1.2413E-01 | -9.8106E-02 | 1.0816E-01 | -2.6222E-02 | 0 |
| 6 | -83.142 | -5.0768E-02 | 1.2352E-01 | -9.0479E-02 | 2.3743E-02 | -5.6459E-03 | 5.169E-03 | 0 |
| 7 | -90 | -1.2084E-01 | 1.1022E-01 | -3.7832E-01 | 6.4916E-01 | -6.4524E-01 | 3.2792E-01 | -6.3588E-02 |
| 8 | 7.1327 | -8.4877E-02 | 1.1532E-01 | -2.0202E-01 | 1.9892E-01 | -1.1881E-01 | 3.9574E-02 | -5.324E-03 |
| 9 | -3.4491 | -1.8189E-02 | 9.1591E-02 | -9.6144E-02 | 4.4335E-02 | -7.1322E-03 | 0 | 0 |
| 10 | -1.2934 | 3.1691E-02 | -3.7742E-02 | 5.2016E-02 | -4.629E-02 | 2.4891E-02 | -6.3902E-03 | 6.0226E-04 |
| 11 | -0.37513 | -9.6183E-02 | -4.0838E-03 | 9.6722E-03 | -5.1785E-03 | 1.041E-03 | -6.5839E-05 | 0 |
| 12 | -1.7546 | -1.1832E-01 | 3.6697E-02 | -9.1016E-03 | 1.0315E-03 | 6.165E-05 | -2.3103E-05 | 1.3435E-06 |
| 13 | -2.0087 | -1.405E-01 | 1.8557E-02 | 4.5278E-03 | -1.396E-03 | 1.2303E-04 | -2.2021E-06 | -1.3479E-07 |
| 14 | -1.723 | -1.5708E-01 | 5.4579E-02 | -1.5502E-02 | 3.2497E-03 | -4.3007E-04 | 3.1103E-05 | -9.2655E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.32 | mm | 0.0346 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.46 | mm | 0.108 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -140.92 | mm | 1.13 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.11 | mm | 0.0329 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.29 | mm | 0.0903 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.06 | mm | 0.0485 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
