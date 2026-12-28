# Miniature camera lens, 6 elements, 2.63 mm, f/2.45

- lens: US8390940B2/embodiment-10
- source: US8390940B2
- example: Embodiment 10, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.63
- f_number: 2.45
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.63 mm at f/2.45, with a
half field of 39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.03875 | 0.327 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.0701 | 0.063 | air | asphere |
| 4 | 57.558 | 0.18 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.47592 | 0.112 | air | asphere |
| 6 | 5.0727 | 0.2 | 1.634 / 23.8 | element 3, asphere |
| 7 | 3.7397 | 0.1 | air | asphere |
| 8 | 1.83142 | 0.268 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.03779 | 0.285 | air | asphere |
| 10 | -4.0023 | 0.315 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.79871 | 0.25 | air | asphere |
| 12 | -7.7526 | 0.236 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.97432 | 0.35 | air | asphere |
| 14 | infinity | 0.242 | 1.517 / 64.2 |  |
| 15 | infinity | 0.213 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.410712 | 5.61822E-02 | 4.48907E-02 | 4.83707E-02 | -3.41755E-01 | 4.12332E-01 | 0 | 0 |
| 3 | -2.66474 | 2.38525E-03 | -2.59822E-02 | 0 | 0 | 0 | 0 | 0 |
| 4 | -30 | -7.80687E-02 | 1.78863E-01 | 0 | 0 | 0 | 0 | 0 |
| 5 | -9.78989 | -1.06381E-01 | -3.20961E-01 | 6.95138E-01 | -2.23654E+00 | 1.50838E+00 | 0 | 0 |
| 6 | -4.39173 | -1.88514E-01 | -9.8921E-01 | 2.6382E-01 | 1.12165E+00 | 2.34183E-01 | 0 | 0 |
| 7 | 25.9678 | -2.17319E-01 | -1.46966E-01 | 2.07711E-01 | 6.33421E-02 | 1.74922E+00 | 0 | 0 |
| 8 | -22.5292 | -1.80484E-01 | -2.50305E-02 | 2.52885E-01 | 1.24402E-02 | -8.42082E-01 | 0 | 0 |
| 9 | -20.4474 | -1.54219E-01 | -9.4003E-02 | 4.53352E-02 | 4.36736E-02 | -8.44201E-02 | 0 | 0 |
| 10 | 14.5567 | -9.36454E-02 | -3.87628E-02 | 1.43575E+00 | -5.44816E+00 | 8.99926E+00 | -7.63581E+00 | 2.71156E+00 |
| 11 | -3.14937 | -1.46943E-01 | 1.03132E-01 | 6.39287E-01 | -6.35834E-01 | -1.58872E-01 | 3.67197E-01 | -1.07436E-01 |
| 12 | -18.849 | -5.02953E-01 | 7.27947E-01 | -6.38489E-01 | 3.83051E-01 | -1.46397E-01 | 3.14689E-02 | -2.8705E-03 |
| 13 | -8.01485 | -3.24521E-01 | 3.53701E-01 | -3.11152E-01 | 1.77138E-01 | -6.43594E-02 | 1.313E-02 | -1.1035E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.63 | mm | 0.0105 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.08 | mm | 0.0166 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.83 | mm | 0.191 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 22.8 | mm | 0.182 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00028 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.58 | mm | 0.0126 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
