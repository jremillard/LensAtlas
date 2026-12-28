# Miniature camera lens, 6 elements, 3.73 mm, f/2.4

- lens: US9201216B2/embodiment-6
- source: US9201216B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.4
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.73 mm at f/2.4, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.041 | 0.273 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.632 | 0.239 | air | asphere |
| 3 | infinity | -0.174 | air | stop |
| 4 | 1.081 | 0.474 | 1.535 / 55.7 | element 2, asphere |
| 5 | 2.726 | 0.05 | air | asphere |
| 6 | 2.02 | 0.4 | 1.632 / 23.4 | element 3, asphere |
| 7 | 1.921 | 0.252 | air | asphere |
| 8 | 5.957 | 0.379 | 1.544 / 55.9 | element 4, asphere |
| 9 | -6.107 | 0.546 | air | asphere |
| 10 | -1.779 | 0.272 | 1.65 / 21.4 | element 5, asphere |
| 11 | -4.174 | 0.165 | air | asphere |
| 12 | 1.515 | 1.07 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.611 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.231 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.5733 | -5.3391E-02 | 8.3785E-02 | -1.1239E-01 | 1.3521E-01 | -7.5429E-02 | 1.6677E-02 | 0 |
| 2 | -12.959 | -7.3823E-02 | -2.4247E-03 | 8.9841E-02 | 2.3533E-03 | -3.5548E-02 | 1.5358E-02 | 0 |
| 4 | -5.1208 | 1.3551E-01 | -8.8183E-02 | -5.6468E-02 | 2.2453E-01 | -2.674E-01 | 1.1107E-01 | 0 |
| 5 | -20 | 5.4066E-04 | 1.3646E-01 | -6.4369E-01 | -6.2114E-02 | 1.0639E+00 | -6.0303E-01 | 0 |
| 6 | -3.7615 | -2.2298E-01 | 3.0813E-01 | -4.5769E-01 | -3.2513E-01 | 1.2084E+00 | -6.2875E-01 | 0 |
| 7 | -2.7572 | -1.2587E-01 | 2.3947E-01 | -5.9659E-01 | 1.0884E+00 | -9.2818E-01 | 3.0669E-01 | 0 |
| 8 | -20 | -8.5908E-03 | -1.0458E-01 | 2.3576E-01 | -3.1458E-01 | 2.2372E-02 | 3.7973E-01 | -2.4653E-01 |
| 9 | 3.8988 | 3.5454E-02 | -2.0406E-01 | 4.5534E-01 | -6.5948E-01 | 4.6423E-01 | -1.0314E-01 | 0 |
| 10 | 0.97761 | 1.269E-01 | -3.4082E-01 | 1.0412E+00 | -2.5039E+00 | 3.3216E+00 | -2.3089E+00 | 6.4598E-01 |
| 11 | -0.26874 | -3.3746E-01 | 7.8792E-01 | -1.2429E+00 | 1.2128E+00 | -7.2187E-01 | 2.3533E-01 | -3.1457E-02 |
| 12 | -16.618 | -1.0988E-01 | 5.3628E-02 | -1.4011E-02 | 1.2121E-03 | 3.0964E-04 | -8.0118E-05 | 5.1703E-06 |
| 13 | -4.3167 | -6.7837E-02 | 2.5879E-02 | -7.0716E-03 | 1.1966E-03 | -1.1998E-04 | 5.2951E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.96 | mm | 0.0477 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 108.9 | mm | 0.871 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.72 | mm | 0.0778 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 109.833): weak element, printed radii and thickness
  too coarse to reproduce it (table gives 109.83).
