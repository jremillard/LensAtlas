# Miniature camera lens, 5 elements, 4.26 mm, f/2.45

- lens: US8736977B2/embodiment-6
- source: US8736977B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 2.45
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.26 mm at f/2.45, with a
half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.163 | air | stop |
| 2 | 1.82055 | 0.655 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.0871 | 0.1 | air | asphere |
| 4 | -4.5045 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | -27.4725 | 0.57 | air | asphere |
| 6 | -1.31589 | 0.284 | 1.64 / 23.3 | element 3, asphere |
| 7 | -1.76477 | 0.386 | air | asphere |
| 8 | -1.80882 | 0.432 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.90997 | 0.1 | air | asphere |
| 10 | 1.68582 | 0.9 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.55038 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.604 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.376 | 2.43026E-02 | -3.87314E-02 | 5.78846E-02 | -6.95431E-02 | 0 | 0 | 0 |
| 3 | -63.8649 | -3.75462E-02 | -1.23816E-02 | -3.28451E-02 | -1.38919E-02 | 0 | 0 | 0 |
| 4 | -11.3631 | -1.89375E-03 | -3.56125E-03 | -3.80298E-02 | 0 | 0 | 0 | 0 |
| 5 | -90 | -2.92908E-02 | -1.00093E-02 | -4.55065E-02 | 0 | 0 | 0 | 0 |
| 6 | 0.362892 | -9.55072E-02 | 8.77833E-02 | 7.81118E-03 | 6.20598E-02 | 0 | 0 | 0 |
| 7 | -0.241713 | -2.41286E-02 | 3.53507E-02 | 5.36983E-03 | 2.33132E-02 | 0 | 0 | 0 |
| 8 | 1 | 3.18965E-01 | -2.74601E-01 | 1.52402E-01 | -4.42844E-02 | 3.98919E-03 | 0 | 0 |
| 9 | -0.878455 | 5.30996E-02 | -1.00825E-02 | 2.15731E-03 | -9.11952E-03 | 8.02151E-03 | -3.19085E-03 | 4.45466E-04 |
| 10 | -4.33799 | -1.32124E-01 | 6.1574E-02 | -1.40644E-02 | 1.75045E-03 | -1.05899E-04 | 1.80333E-06 | 0 |
| 11 | -3.97602 | -7.37207E-02 | 2.22614E-02 | -4.70023E-03 | 6.29293E-04 | -4.22908E-05 | 7.92731E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.46 | mm | 0.0677 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.74 | mm | 0.0859 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 124.29 | mm | 0.994 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 27.45 | mm | 0.22 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
