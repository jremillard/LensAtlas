# Miniature camera lens, 4 elements, 3.09 mm, f/2.1

- lens: US8274593B2/embodiment-3
- source: US8274593B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.09
- f_number: 2.1
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has
4 elements and 8 aspheric surfaces. The focal length is 3.09 mm at f/2.1, with a half field of 36.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.5006 | 2 | 1.634 / 23.8 | element 1, asphere |
| 2 | 2.47425 | 0.489 | air | asphere |
| 3 | -33.67 | 0.482 | 1.544 / 55.9 | element 2, asphere |
| 4 | -2.73214 | -0.07 | air | asphere |
| 5 | infinity | 1.115 | air | stop |
| 6 | 5.5004 | 1.469 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.20316 | 0.14 | air | asphere |
| 8 | 6.313 | 0.756 | 1.633 / 23.4 | element 4, asphere |
| 9 | 1.14079 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.53939 | 1.37327E-02 | 4.71795E-05 | -7.91231E-05 | 3.68356E-05 | -2.26837E-06 | 0 |
| 2 | 1.47656 | 9.1461E-02 | 5.02224E-02 | -4.80674E-02 | 1.14708E-01 | -2.95469E-03 | 0 |
| 3 | -129.641 | -1.63317E-02 | -7.43426E-02 | 1.25266E-01 | -1.84266E-01 | 0 | 0 |
| 4 | -2.98316 | -8.39426E-02 | -3.01665E-03 | -9.54436E-02 | 3.99353E-02 | 0 | 0 |
| 6 | -1 | 1.29292E-02 | -1.18506E-02 | 5.23052E-03 | -1.5544E-03 | 2.9522E-04 | -9.65038E-06 |
| 7 | -1.30628 | 9.78797E-02 | -7.41212E-02 | 3.56386E-02 | -9.87958E-03 | 1.25012E-03 | 0 |
| 8 | 0 | -1.10014E-01 | 3.1985E-02 | -1.7282E-02 | 5.65889E-03 | -6.1112E-04 | 0 |
| 9 | -4.74023 | -6.78327E-02 | 2.32048E-02 | -7.56544E-03 | 1.48004E-03 | -1.3579E-04 | 3.9406E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.09 | mm | 0.0124 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.81 | mm | 0.0625 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.43 | mm | 0.0434 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.97 | mm | 0.0158 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.33 | mm | 0.0186 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
