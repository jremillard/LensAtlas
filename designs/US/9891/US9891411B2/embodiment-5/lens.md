# Wide-angle lens, 5 elements, 3.937 mm, f/1.7

- lens: US9891411B2/embodiment-5
- source: US9891411B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.937
- f_number: 1.7
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.937 mm at
f/1.7, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.031 | air | stop |
| 2 | 2.302381135 | 0.761 | 1.515 / 56.55 | element 1, asphere |
| 3 | 10.74377054 | 0 | air | asphere |
| 4 | infinity | 0.282 | air |  |
| 5 | 7.812128374 | 0.361 | 1.642 / 22.46 | element 2, asphere |
| 6 | 4.421094839 | 0.155 | air | asphere |
| 7 | 7.808758551 | 0.34 | 1.545 / 55.96 | element 3, asphere |
| 8 | 7.663703119 | 0.395 | air | asphere |
| 9 | 13.81304086 | 0.742 | 1.545 / 55.96 | element 4, asphere |
| 10 | -1.650220635 | 0.303 | air | asphere |
| 11 | 3.460875874 | 0.5 | 1.515 / 56.55 | element 5, asphere |
| 12 | 0.985857293 | 0.461 | air | asphere |
| 13 | infinity | 0.42 | 1.517 / 64.13 |  |
| 14 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.336745 | 2.985777E-02 | 4.51703E-02 | -1.604871E-01 | 2.301663E-01 | -1.95443E-01 | 9.013439E-02 | -1.846322E-02 |
| 3 | 26.49605 | -4.674052E-02 | -2.63769E-02 | -1.439785E-02 | 1.664371E-02 | -1.869822E-03 | -4.155792E-03 | 1.154699E-03 |
| 5 | -89.99883 | -1.342554E-03 | -2.064233E-01 | 3.438983E-01 | -5.392155E-01 | 5.100795E-01 | -2.430885E-01 | 4.577762E-02 |
| 6 | -41.56327 | 5.09917E-02 | -1.037766E-01 | 1.421519E-01 | -1.783075E-01 | 1.460551E-01 | -6.423941E-02 | 1.101323E-02 |
| 7 | -13.85068 | -1.177711E-01 | 7.334957E-02 | 5.462286E-02 | -9.1846E-02 | 5.317056E-02 | -1.356383E-02 | 1.293691E-03 |
| 8 | -89.99999 | -1.409531E-01 | 8.434419E-02 | -1.60847E-01 | 2.347512E-01 | -1.843923E-01 | 7.598789E-02 | -1.203887E-02 |
| 9 | 10.64204 | 1.641834E-02 | 1.413628E-02 | -7.982948E-02 | 7.86331E-02 | -4.373871E-02 | 1.308142E-02 | -1.72227E-03 |
| 10 | -3.562648 | 2.608929E-02 | 4.961555E-02 | -7.304954E-02 | 4.304671E-02 | -1.491109E-02 | 2.870592E-03 | -2.280135E-04 |
| 11 | -89.99972 | -1.293398E-01 | 5.109E-02 | -2.637663E-02 | 9.966566E-03 | -1.99967E-03 | 2.000548E-04 | -7.991174E-06 |
| 12 | -4.79809 | -7.681466E-02 | 3.119816E-02 | -9.94043E-03 | 2.079804E-03 | -2.692596E-04 | 1.931127E-05 | -5.899494E-07 |

| surface | A18 |
|---|---|
| 2 | 5.170214E-05 |
| 3 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.937 | mm | 0.0157 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.507 | mm | 0.0441 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.414 | mm | 0.131 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4396.48 | mm | 35.2 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.745 | mm | 0.022 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.867 | mm | 0.0229 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -16.5537): patent's element focal length is at the 555
  nm reference; the printed index 1.642 is the d-line value.
