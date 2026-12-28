# Miniature camera lens, 2 elements, 2.7 mm, f/3

- lens: US8736986B2/embodiment-8
- source: US8736986B2
- example: Embodiment 8, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.7
- f_number: 3
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 2 elements and 4 aspheric surfaces. The focal length is 2.7 mm at f/3, with a half field of
29.8 degrees.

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
- Half field: 29.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.805 | 0.563 | 1.53 / 55.8 | element 1, asphere |
| 2 | -58.864 | 0.1 | air | asphere |
| 3 | infinity | 0.761 | air | stop |
| 4 | 2.812 | 0.905 | 1.583 / 30.2 | element 2, asphere |
| 5 | 3.586 | 0.3 | air | asphere |
| 6 | infinity | 0.2 | 1.517 / 64.2 |  |
| 7 | infinity | 0.609 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.1011 | -1.7076E-02 | -1.465E-01 | -2.4094E-01 | 7.3965E-01 | -1.3943E+00 | 7.0426E-01 | 0 |
| 2 | -100 | -1.7508E-01 | -2.2063E-01 | -2.084E-01 | 1.7471E+00 | -1.3939E+00 | -9.6263E-06 | 0 |
| 4 | 3.8977 | -2.0375E-01 | 1.3417E-01 | -1.3686E+00 | 3.1317E+00 | -3.0519E+00 | 2.0465E-01 | 0 |
| 5 | 1.4084 | 7.0549E-03 | -1.5977E-01 | 1.0028E-01 | -4.8945E-02 | 1.6473E-02 | -7.8777E-03 | 1.6093E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7 | mm | 0.051 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.6 | mm | 0.125 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
