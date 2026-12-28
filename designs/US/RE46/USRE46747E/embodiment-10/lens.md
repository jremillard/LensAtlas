# Miniature camera lens, 5 elements, 2.18 mm, f/2.37

- lens: USRE46747E/embodiment-10
- source: USRE46747E
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2.37
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.18 mm at f/2.37, with a half field of
38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.106 | air | stop |
| 2 | 0.94622 | 0.311 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.62146 | 0.059 | air | asphere |
| 4 | 2.20241 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.44983 | 0.152 | air | asphere |
| 6 | 107.6054 | 0.309 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.41396 | 0.184 | air | asphere |
| 8 | -0.77059 | 0.245 | 1.65 / 21.4 | element 4, asphere |
| 9 | -0.88432 | 0.156 | air | asphere |
| 10 | 1.34089 | 0.443 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.67884 | 0.3 | air | asphere |
| 12 | infinity | 0.1 | 1.516 / 64.1 |  |
| 13 | infinity | 0.235 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0146061 | 3.37599E-02 | 7.78434E-02 | 7.69186E-01 | -9.98338E-01 | -1.10184E+00 | 8.55183E-02 | 0 |
| 3 | -70 | -3.03077E-01 | 3.05948E-01 | -1.97098E+00 | 6.04596E+00 | 2.45861E-02 | -1.22676E-01 | 0 |
| 4 | -39.6271 | -7.77909E-01 | -1.95684E-02 | -2.03011E-01 | 4.23651E+00 | -3.52173E-02 | 7.84952E-02 | 0 |
| 5 | -10.2906 | -2.14063E-01 | 2.35089E-01 | -1.5808E+00 | 2.91597E+00 | -3.96619E-02 | 2.46422E-02 | 0 |
| 6 | 3 | -2.28979E-01 | 6.69017E-02 | 1.286E+00 | -3.37515E+00 | -1.70242E+00 | 2.93705E+00 | -1.818E+00 |
| 7 | 0.270188 | -1.70333E-01 | 2.19899E-01 | 7.98596E-01 | 2.51173E+00 | 8.92554E-01 | 2.55808E-03 | 0 |
| 8 | -4.14893 | 2.04663E-02 | -6.09374E-01 | 1.78921E+00 | -1.13233E+00 | -2.91155E-02 | -1.18708E-01 | -4.65095E-01 |
| 9 | -1.20712 | 5.18742E-01 | -4.22724E-01 | 1.40891E-01 | 2.88751E-01 | -8.26757E-02 | -1.9688E-01 | -5.67914E-02 |
| 10 | -24.8815 | -4.22592E-01 | 1.6921E-01 | -1.70236E-02 | 2.1153E-02 | 1.00165E-02 | -2.06915E-03 | -6.01017E-03 |
| 11 | -6.63032 | -2.00639E-01 | 9.10051E-02 | -3.93732E-02 | 3.33614E-03 | -9.89022E-04 | 6.25253E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.42 | mm | 0.0594 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.57 | mm | 0.0206 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -60.83 | mm | 0.487 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.31 | mm | 0.0265 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
