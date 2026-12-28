# Miniature camera lens, 4 elements, 2.76 mm, f/2

- lens: US8432622B2/embodiment-4
- source: US8432622B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.76 mm at f/2, with a half field of
38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.84075 | 0.6 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.22286 | 3.712 | air | asphere |
| 3 | infinity | 0.103 | air | stop |
| 4 | -44.7527 | 2 | 1.53 / 55.8 | element 2, asphere |
| 5 | -1.0979 | 0.15 | air | asphere |
| 6 | 3.125 | 0.5 | 1.614 / 25.6 | element 3, asphere |
| 7 | 0.93544 | 0.457 | air | asphere |
| 8 | 16.3852 | 1.386 | 1.53 / 55.8 | element 4, asphere |
| 9 | -2.24088 | 1.3 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.876 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.867294 | 1.00054E-02 | -1.63376E-03 | -1.40452E-04 | 1.00929E-05 |
| 2 | -0.719123 | 1.98156E-02 | -7.51264E-03 | 7.86033E-04 | -3.85019E-04 |
| 4 | 3 | -3.55734E-02 | -3.12025E-02 | 1.54325E-02 | -1.6938E-02 |
| 5 | -3.44933 | -7.42926E-02 | 5.92692E-03 | 2.1942E-03 | -1.59713E-03 |
| 6 | -1 | -1.16806E-01 | 2.37448E-02 | 3.43034E-04 | -4.59413E-04 |
| 7 | -3.41183 | -2.24934E-02 | 4.80846E-03 | -2.28082E-04 | -1.52238E-04 |
| 8 | 3 | 4.3935E-02 | -6.24335E-03 | -3.22931E-04 | 1.29709E-04 |
| 9 | -0.6031 | 1.96186E-02 | -1.90981E-03 | 1.39267E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.011 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.36 | mm | 0.0829 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.09 | mm | 0.0167 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.38 | mm | 0.019 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.82 | mm | 0.0306 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
