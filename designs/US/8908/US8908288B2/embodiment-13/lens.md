# Miniature camera lens, 5 elements, 3.36 mm, f/2.4

- lens: US8908288B2/embodiment-13
- source: US8908288B2
- example: Embodiment 13, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- f_number: 2.4
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.36 mm at f/2.4, with a
half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.025 | air | stop |
| 2 | 2.962 | 0.548 | 1.544 / 55.9 | element 1, asphere |
| 3 | 29.705 | 0.168 | air | asphere |
| 4 | 7.63 | 0.532 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.499 | 0.186 | air | asphere |
| 6 | -1.931 | 0.3 | 1.633 / 23.4 | element 3, asphere |
| 7 | -16.205 | 0.21 | air | asphere |
| 8 | -11.76 | 1.012 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.841 | 0.07 | air | asphere |
| 10 | 3.041 | 0.506 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.7 | 0.85 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.419 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.4544 | -2.8978E-02 | -1.6427E-02 | -7.6389E-02 | 4.6871E-02 | -8.7563E-02 | 0 |
| 3 | -15 | -1.562E-01 | -1.5905E-01 | 1.011E-01 | -1.314E-01 | 3.3716E-02 | 0 |
| 4 | -15 | -1.4527E-01 | -1.6398E-01 | -5.0097E-02 | -7.8923E-02 | 6.1352E-03 | 0 |
| 5 | -15 | -5.0441E-02 | -1.778E-01 | 3.1809E-03 | 1.8381E-02 | -8.4816E-03 | 0 |
| 6 | -4.1176 | -1.0231E-01 | -4.0379E-02 | -1.1049E-02 | 5.5871E-02 | -1.7437E-02 | 0 |
| 7 | 4.0204 | -6.3289E-02 | 4.7638E-03 | 8.0429E-03 | 3.0615E-03 | -2.4581E-03 | 0 |
| 8 | 15 | -2.9332E-02 | -3.2304E-02 | -4.0498E-02 | 2.4665E-02 | -3.0539E-04 | 0 |
| 9 | -3.6062 | -9.319E-02 | 4.1E-03 | -1.3812E-03 | -2.6976E-03 | -1.8323E-04 | 1.0395E-03 |
| 10 | -15 | -7.6472E-02 | -4.8767E-02 | 3.361E-02 | -3.0136E-03 | -1.9449E-03 | 3.3436E-04 |
| 11 | -3.8893 | -7.8371E-02 | 2.0182E-02 | -3.4054E-03 | 4.0522E-04 | -5.0325E-05 | 3.5989E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6 | mm | 0.051 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.28 | mm | 0.0422 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.49 | mm | 0.0279 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.61 | mm | 0.0129 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.85 | mm | 0.0148 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
