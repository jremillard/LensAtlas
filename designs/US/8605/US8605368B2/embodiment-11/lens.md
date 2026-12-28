# Miniature camera lens, 5 elements, 2.84 mm, f/2.6

- lens: US8605368B2/embodiment-11
- source: US8605368B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.84
- f_number: 2.6
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.84 mm at f/2.6, with a
half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.035 | air | stop |
| 2 | 1.2198 | 0.4 | 1.535 / 56.3 | element 1, asphere |
| 3 | 10.5263 | 0.215 | air | asphere |
| 4 | -5.8165 | 0.165 | 1.65 / 21.4 | element 2, asphere |
| 5 | -72.1501 | 0.137 | air | asphere |
| 6 | -3.7519 | 0.185 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5 | 0.285 | air | asphere |
| 8 | 3.5549 | 0.291 | 1.535 / 56.3 | element 4, asphere |
| 9 | -9.5964 | 0.377 | air | asphere |
| 10 | 0.85129 | 0.25 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.51311 | 0.49 | air | asphere |
| 12 | infinity | 0.147 | 1.517 / 64.2 |  |
| 13 | infinity | 0.249 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.48356 | 6.46218E-02 | -6.32062E-03 | -9.58044E-02 | 3.39768E-02 | 0 | 0 | 0 |
| 3 | -87.0706 | -1.00064E-01 | 6.43714E-02 | -2.64214E-01 | 4.42581E-01 | 0 | 0 | 0 |
| 4 | -8.62441 | -9.74958E-02 | 2.39915E-01 | 1.01268E-01 | 0 | 0 | 0 | 0 |
| 5 | -90 | 1.03087E-01 | 3.09758E-01 | -3.90878E-01 | 0 | 0 | 0 | 0 |
| 6 | -58.4402 | 5.21222E-02 | 1.18863E-01 | 5.18111E-01 | -6.72042E-01 | 0 | 0 | 0 |
| 7 | -90 | -1.55482E-01 | 1.31222E-01 | 1.69033E-01 | 4.58161E-01 | 0 | 0 | 0 |
| 8 | -21.3299 | 3.67746E-01 | -1.00449E+00 | 1.31262E+00 | -1.4574E+00 | 5.4874E-01 | 0 | 0 |
| 9 | 1 | 4.35811E-01 | -3.63597E-01 | -1.97618E-03 | -2.03681E-01 | 4.5588E-01 | -2.74013E-01 | 5.30643E-02 |
| 10 | -16.1287 | -5.49149E-01 | 4.14866E-01 | -1.54485E-01 | 3.89389E-02 | -7.20487E-03 | 5.08947E-04 | 0 |
| 11 | -5.88399 | -3.17776E-01 | 2.17987E-01 | -1.11018E-01 | 2.48639E-02 | -3.77292E-04 | -4.58865E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.75 | mm | 0.078 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -29.14 | mm | 0.233 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.89 | mm | 0.0391 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.25 | mm | 0.026 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
