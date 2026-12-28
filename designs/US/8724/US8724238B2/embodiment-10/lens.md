# Miniature camera lens, 5 elements, 3.32 mm, f/2.3

- lens: US8724238B2/embodiment-10
- source: US8724238B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.32
- f_number: 2.3
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Monofocal optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.32 mm at f/2.3, with a
half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.229 | air | stop |
| 2 | 1.222 | 0.565 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.905 | 0.191 | air | asphere |
| 4 | 4.331 | 0.272 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.584 | 0.172 | air | asphere |
| 6 | -9.701 | 0.421 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.796 | 0.131 | air | asphere |
| 8 | -0.76 | 0.355 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.957 | 0.5 | air | asphere |
| 10 | -1.191 | 0.476 | 1.544 / 55.9 | element 5, asphere |
| 11 | infinity | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.249 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.21192 | -1.5519E-02 | 1.6082E-01 | -5.1024E-01 | 8.7947E-01 | -4.8148E-01 | -2.5526E-01 | 0 |
| 3 | 0.51611 | -1.3115E-01 | -8.5401E-05 | 1.0426E-01 | -8.4881E-01 | 4.1093E-01 | -5.8443E-01 | 0 |
| 4 | -20 | -6.4461E-01 | 3.5622E-01 | -1.1973E+00 | 1.0699E+00 | 4.5299E-01 | -1.2299E+00 | 0 |
| 5 | -0.84038 | -4.1665E-01 | 4.0864E-01 | -4.1033E-01 | -2.9789E-01 | 9.4071E-01 | -1.2521E-01 | 0 |
| 6 | -1 | 4.683E-04 | 4.1621E-01 | -5.7889E-02 | -4.3098E-01 | -1.1999E+00 | 3.4584E+00 | -2.1947E+00 |
| 7 | -0.62424 | 6.8473E-01 | -1.5513E-01 | 1.6406E-01 | 3.0853E-01 | -3.9661E-01 | 1.3289E-01 | -9.6026E-02 |
| 8 | -2.0898 | 7.6667E-01 | -8.183E-01 | 8.5486E-01 | -6.5767E-01 | 1.3788E-01 | 1.8381E-01 | -1.1976E-01 |
| 9 | -1.0377 | 3.732E-01 | -2.0792E-01 | 1.7355E-01 | 4.4947E-02 | -8.1593E-02 | -4.4071E-02 | 3.3142E-02 |
| 10 | -4.312 | -1.0708E-01 | 1.0374E-01 | -1.1503E-01 | 5.6438E-02 | 2.9625E-02 | -2.9793E-02 | 6.1109E-03 |
| 11 | -1 | -4.3022E-02 | 2.3964E-02 | -2.9141E-02 | 1.3299E-02 | -1.6211E-03 | -5.7057E-04 | 1.5325E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.32 | mm | 0.0133 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.06 | mm | 0.0325 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.57 | mm | 0.0126 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.38 | mm | 0.155 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.19 | mm | 0.0175 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
