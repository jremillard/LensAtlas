# Miniature camera lens, 5 elements, 4.41 mm, f/2.48

- lens: US8456757B2/table-19
- source: US8456757B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- f_number: 2.48
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.41 mm at f/2.48, with a
half field of 33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5861 | 0.693 | 1.544 / 55.9 | element 1, asphere |
| 2 | -8.2365 | 0.032 | air | asphere |
| 3 | infinity | 0.071 | air | stop |
| 4 | -7.5373 | 0.28 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.92977 | 0.281 | air | asphere |
| 6 | 3.2489 | 0.291 | 1.634 / 23.8 | element 3, asphere |
| 7 | 4.0385 | 0.464 | air | asphere |
| 8 | -3.5296 | 0.907 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.09498 | 0.474 | air | asphere |
| 10 | -1.064 | 0.35 | 1.544 / 55.9 | element 5, asphere |
| 11 | -5.32 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.718808 | 1.45322E-02 | 1.11999E-02 | -3.50932E-02 | 3.93309E-02 | -2.4668E-02 | 0 |
| 2 | -1 | 8.23012E-02 | -9.44761E-02 | 9.03704E-02 | -9.53522E-02 | 3.6686E-02 | 0 |
| 4 | 1.2807 | 1.73026E-01 | -1.54764E-01 | 1.77281E-01 | -1.28798E-01 | 4.09818E-02 | 0 |
| 5 | -19.0457 | 1.62357E-01 | -7.32961E-02 | 6.412E-02 | 3.95562E-02 | -2.93494E-02 | 0 |
| 6 | -53.4729 | 1.18653E-02 | -1.81555E-01 | 1.0335E-01 | -2.80814E-03 | 0 | 0 |
| 7 | -53.4581 | -2.31967E-02 | -3.45827E-02 | -3.00952E-02 | 3.0342E-02 | 1.64141E-02 | -6.05809E-03 |
| 8 | 4.08788 | -1.0407E-01 | 5.35623E-02 | 1.85905E-02 | -2.40069E-02 | -2.27144E-03 | 6.19676E-03 |
| 9 | -0.790759 | 4.74265E-02 | -2.52696E-02 | 3.92005E-02 | -1.00443E-02 | -5.25842E-04 | 1.35472E-04 |
| 10 | -1.67694 | 1.14871E-01 | -3.7649E-02 | 6.34757E-03 | -7.40747E-04 | 2.97786E-05 | 1.26745E-06 |
| 11 | -1 | 4.09053E-02 | -2.27063E-02 | 4.14248E-03 | -3.05237E-04 | -2.45811E-05 | 2.22362E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.41 | mm | 0.0176 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.29 | mm | 0.0263 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.93 | mm | 0.183 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.52 | mm | 0.0202 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
