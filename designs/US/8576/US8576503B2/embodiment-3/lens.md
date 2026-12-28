# Miniature camera lens, 4 elements, 3.32 mm, f/2.6

- lens: US8576503B2/embodiment-3
- source: US8576503B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.32
- f_number: 2.6
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.32 mm at f/2.6, with a
half field of 33.3 degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.22411 | 0.499 | 1.535 / 56.3 | element 1, asphere |
| 2 | 7.4471 | 0.041 | air | asphere |
| 3 | infinity | 0.251 | air | stop |
| 4 | -8.5942 | 0.292 | 1.634 / 23.8 | element 2, asphere |
| 5 | 5.4326 | 0.337 | air | asphere |
| 6 | -1.30178 | 0.34 | 1.634 / 23.8 | element 3, asphere |
| 7 | -2.29555 | 0.075 | air | asphere |
| 8 | 1.01529 | 0.747 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.57535 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.716264 | 7.28466E-02 | -1.55769E-01 | 6.2172E-01 | -8.63411E-01 | -1.19681E-03 |
| 2 | -1 | -3.36086E-02 | -5.08219E-02 | -5.13164E-01 | 4.44357E-01 | -9.86714E-07 |
| 4 | -109.884 | -7.32347E-02 | -7.50199E-01 | 1.33756E+00 | -1.05866E+00 | -1.01429E-06 |
| 5 | 5 | 1.63256E-01 | -6.47555E-01 | 8.814E-01 | -6.00338E-01 | 4.16787E-01 |
| 6 | -18.9192 | -2.47703E-02 | -2.92997E-02 | 2.01168E-02 | -2.25189E-01 | -1.14142E-01 |
| 7 | 2.8167 | -2.05671E-01 | 4.70564E-01 | -3.2291E-01 | 8.04884E-02 | 2.37546E-02 |
| 8 | -8.84601 | -2.38339E-01 | 1.44734E-01 | -3.6611E-02 | 3.49936E-03 | 0 |
| 9 | -4.62311 | -1.82868E-01 | 8.21792E-02 | -2.9557E-02 | 5.84724E-03 | -4.64142E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.32 | mm | 0.0133 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.67 | mm | 0.0214 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.21 | mm | 0.0417 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.47 | mm | 0.0438 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.65 | mm | 0.0292 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
