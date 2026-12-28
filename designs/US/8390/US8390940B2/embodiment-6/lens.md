# Miniature camera lens, 6 elements, 2.7 mm, f/2.5

- lens: US8390940B2/embodiment-6
- source: US8390940B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.7
- f_number: 2.5
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.7 mm at f/2.5, with a
half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.16991 | 0.456 | 1.544 / 55.9 | element 1, asphere |
| 2 | 75.5727 | 0.02 | air | asphere |
| 3 | infinity | 0.01 | air | stop |
| 4 | 2.29299 | 0.18 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.19871 | 0.173 | air | asphere |
| 6 | 21.568 | 0.279 | 1.544 / 55.9 | element 3, asphere |
| 7 | -6.6082 | 0.113 | air | asphere |
| 8 | -31.1585 | 0.242 | 1.633 / 23.4 | element 4, asphere |
| 9 | 7.1489 | 0.211 | air | asphere |
| 10 | -4.2102 | 0.484 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.6714 | 0.207 | air | asphere |
| 12 | -2.8591 | 0.22 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.89358 | 0.3 | air | asphere |
| 14 | infinity | 0.242 | 1.517 / 64.2 |  |
| 15 | infinity | 0.214 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.430835 | 4.31747E-02 | 3.04722E-02 | -8.45348E-02 | 2.81894E-01 | -3.57304E-01 | 0 | 0 |
| 2 | 50 | 1.04952E-01 | -1.09247E-01 | 0 | 0 | 0 | 0 | 0 |
| 4 | -16.3885 | 3.92158E-02 | 7.05671E-02 | 0 | 0 | 0 | 0 | 0 |
| 5 | -4.55601 | 9.46911E-02 | 1.14332E-01 | 6.32428E-01 | -2.32978E+00 | 3.98089E+00 | 0 | 0 |
| 6 | -85.9802 | -7.26375E-02 | -2.50995E-01 | -8.5438E-04 | -8.20425E-01 | 3.92693E-01 | 0 | 0 |
| 7 | 42.3073 | -1.57851E-01 | -2.4663E-01 | 8.95339E-02 | -6.48912E-01 | -2.93592E-01 | 0 | 0 |
| 8 | 50 | -4.37978E-01 | -2.58356E-01 | 4.16538E-01 | 1.73955E-01 | -5.82489E-01 | 0 | 0 |
| 9 | -90 | -2.28814E-01 | -1.04095E-01 | -4.93481E-03 | 1.06772E-01 | 1.19135E-01 | 0 | 0 |
| 10 | 15.0218 | -3.84874E-03 | -1.22217E-01 | 1.48942E+00 | -5.45124E+00 | 8.99912E+00 | -7.6579E+00 | 2.66959E+00 |
| 11 | -3.31632 | -1.92393E-01 | 4.08536E-02 | 6.52749E-01 | -6.1032E-01 | -1.49034E-01 | 3.66648E-01 | -1.15623E-01 |
| 12 | -48.681 | -5.18015E-01 | 7.25294E-01 | -6.37437E-01 | 3.83382E-01 | -1.46329E-01 | 3.14405E-02 | -2.89065E-03 |
| 13 | -9.05639 | -3.09567E-01 | 3.54311E-01 | -3.16395E-01 | 1.79595E-01 | -6.4355E-02 | 1.29315E-02 | -1.09534E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.13 | mm | 0.033 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.33 | mm | 0.0746 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.17 | mm | 0.0734 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.4 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.23 | mm | 0.00984 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
