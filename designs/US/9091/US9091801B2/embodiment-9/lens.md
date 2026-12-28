# Miniature camera lens, 5 elements, 3.77 mm, f/2.2

- lens: US9091801B2/embodiment-9
- source: US9091801B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 2.2
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.77 mm at f/2.2, with a half field
of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.238 | air | stop |
| 2 | 1.504 | 0.463 | 1.535 / 55.7 | element 1, asphere |
| 3 | 3.166 | 0.05 | air | asphere |
| 4 | 3.134 | 0.325 | 1.543 / 56.5 | element 2, asphere |
| 5 | 4.695 | 0.364 | air | asphere |
| 6 | -5.923 | 0.333 | 1.634 / 23.8 | element 3, asphere |
| 7 | -7.692 | 0.476 | air | asphere |
| 8 | -15.118 | 0.471 | 1.632 / 23.4 | element 4, asphere |
| 9 | 21.887 | 0.07 | air | asphere |
| 10 | 1.615 | 0.899 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.428 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20228 | -2.1256E-02 | 7.1997E-02 | -2.2994E-01 | 3.1591E-01 | -2.2291E-01 | 3.1947E-02 | 2.4448E-02 |
| 3 | -28.291 | -1.1085E-01 | -1.2551E-01 | 7.6396E-01 | -1.3548E+00 | 1.2806E+00 | -4.5754E-01 | 0 |
| 4 | -2.2991 | -2.4135E-01 | 3.2528E-02 | 6.8945E-01 | -1.1797E+00 | 9.9746E-01 | -3.135E-01 | 0 |
| 5 | -2.2569 | -8.5293E-02 | -6.1774E-02 | 2.2688E-01 | -1.6335E-01 | -3.7343E-01 | 3.3901E-01 | 0 |
| 6 | 5 | -1.6206E-01 | -2.0004E-01 | -2.1738E-01 | 2.1188E+00 | -5.0467E+00 | 5.2337E+00 | -1.9352E+00 |
| 7 | -2.3725 | -1.0368E-01 | -3.5011E-02 | -5.8122E-01 | 1.9343E+00 | -2.6222E+00 | 1.7692E+00 | -4.3698E-01 |
| 8 | 2.6225 | 3.0938E-01 | -6.0053E-01 | 5.7172E-01 | -3.96E-01 | 1.5674E-01 | -3.0148E-02 | 2.5747E-03 |
| 9 | 5 | 1.2101E-01 | -1.585E-01 | 8.9516E-02 | -3.8896E-02 | 1.2203E-02 | -2.1497E-03 | 1.5022E-04 |
| 10 | -1.4683 | -3.4105E-01 | 2.0063E-01 | -7.2039E-02 | 1.6732E-02 | -2.4296E-03 | 1.9924E-04 | -7.0989E-06 |
| 11 | -3.3599 | -1.5579E-01 | 8.6102E-02 | -3.8465E-02 | 1.1318E-02 | -1.9625E-03 | 1.7941E-04 | -6.6425E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.88 | mm | 0.039 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.17 | mm | 0.129 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -43.83 | mm | 0.351 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.08 | mm | 0.113 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 35.01 | mm | 0.28 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
