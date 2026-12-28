# Wide-angle lens, 6 elements, 2.047 mm, f/4.924

- lens: US9645359B2/embodiment-2
- source: US9645359B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.047
- f_number: 4.924
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 2.047 mm at
f/4.92, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.97371 | 0.203162 | 1.565 / 58 | element 1, asphere |
| 2 | 0.78784 | 0.712226 | air | asphere |
| 3 | 4.82706 | 0.439626 | 1.583 / 30.2 | element 2, asphere |
| 4 | -3.69268 | 0.03092 | air | asphere |
| 5 | infinity | 0.009165 | air | stop |
| 6 | -4.49611 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | 3.56082 | 0.05073 | air | asphere |
| 8 | 5.05777 | 0.472544 | 1.565 / 58 | element 4, asphere |
| 9 | -1.07606 | 0.390595 | air | asphere |
| 10 | -11.2901 | 0.388801 | 1.565 / 58 | element 5, asphere |
| 11 | -2.41939 | 1.120529 | air | asphere |
| 12 | -1.23331 | 0.347001 | 1.65 / 21.4 | element 6, asphere |
| 13 | -3.49542 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | air |  |
| 15 | infinity | 0.142261 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.052093 | -3.23322E-02 | 3.64212E-03 | 2.83909E-03 | 2.49633E-04 | 1.16284E-14 | -2.5343E-16 |
| 2 | -0.09595 | -4.70699E-02 | -4.11885E-02 | -2.79695E-02 | -7.51679E-02 | -1.99934E-15 | -6.54908E-17 |
| 3 | -33.68038 | -2.77955E-02 | -2.89444E-02 | -7.28625E-03 | 5.94054E-03 | -1.93617E-15 | -6.46706E-17 |
| 4 | -47.406542 | 9.36098E-02 | -1.01712E+00 | 2.77923E+00 | -3.23386E+00 | -1.87736E-15 | -6.45787E-17 |
| 6 | 0.613002 | -1.68501E-02 | -1.1835E+00 | -1.2148E+00 | 2.20353E+01 | -1.87837E-15 | -6.45787E-17 |
| 7 | -23.295455 | -8.88002E-02 | -1.39473E-01 | 8.16944E-01 | -2.49638E+00 | -1.88284E-15 | -6.45713E-17 |
| 8 | -50 | -4.85617E-02 | 2.46135E-01 | -9.6862E-02 | -1.59469E-01 | -1.93821E-15 | -6.45932E-17 |
| 9 | 0.057123 | -1.8134E-02 | -6.0384E-03 | -1.93344E-01 | 8.38336E-01 | -1.97997E-15 | -6.45632E-17 |
| 10 | -3.503023 | -3.64127E-03 | -2.47003E-05 | 1.64565E-03 | 2.37032E-03 | -5.33884E-16 | -5.73632E-17 |
| 11 | -0.071073 | 9.42338E-03 | 1.86442E-03 | -1.38891E-04 | -1.41133E-03 | 5.37638E-15 | -5.99639E-17 |
| 12 | 0.011656 | -6.93004E-02 | 1.14337E-02 | -4.55471E-03 | -2.39992E-03 | -2.64404E-14 | -1.50088E-16 |
| 13 | 1.56709 | -1.46364E-02 | 5.09508E-04 | 4.45135E-04 | 1.12229E-04 | 2.16158E-05 | -1.87845E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.0473 | mm | 0.00819 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.46637 | mm | 0.0197 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.63669 | mm | 0.0291 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.00216 | mm | 0.024 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.61037 | mm | 0.0129 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.34811 | mm | 0.0428 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.09551 | mm | 0.0248 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, aspheric terms.
- **Doubtful value** `f_element3` (calculated -3.02746): patent's element focal lengths are for its
  555 nm reference wavelength, indices are d-line.
- **Doubtful value** `f_element6` (calculated -3.12043): same 555 nm reference.
