# Miniature camera lens, 4 elements, 8.86 mm, f/2.83

- lens: US10306031B2/embodiment-8
- source: US10306031B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.86
- f_number: 2.83
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
assembly, imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 8.86 mm at f/2.83, with a half field of 15.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.9 | air |  |
| 2 | infinity | 2.4 | air |  |
| 3 | infinity | -0.09 | air |  |
| 4 | 2.483 | 1.727 | 1.545 / 56 | element 1, asphere |
| 5 | -7.182 | 0.05 | air | asphere |
| 6 | infinity | 0.136 | air | stop |
| 7 | -2.297 | 0.576 | 1.614 / 26 | element 2, asphere |
| 8 | 15.616 | 0.358 | air | asphere |
| 9 | 6.044 | 0.812 | 1.639 / 23.5 | element 3, asphere |
| 10 | -4.521 | 0.261 | air | asphere |
| 11 | -1.289 | 0.351 | 1.614 / 26 | element 4, asphere |
| 12 | -2.179 | 3.8 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.831 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.42827 | -8.1855E-04 | 7.6709E-04 | -2.2094E-03 | 8.1352E-04 | -2.2251E-04 | 0 | 0 |
| 5 | 17.769 | 5.0208E-02 | -2.8636E-02 | -9.7261E-03 | 1.2392E-02 | -3.8958E-03 | 4.6079E-04 | 0 |
| 7 | -1.1983 | 2.0001E-01 | -1.6276E-01 | 1.0328E-01 | -4.6509E-02 | 1.3348E-02 | -1.6912E-03 | 0 |
| 8 | -56.857 | 1.1332E-01 | -7.9052E-02 | 2.253E-02 | 4.0573E-02 | -4.0054E-02 | 1.242E-02 | 0 |
| 9 | -9.4644 | -7.5275E-02 | 7.0534E-03 | -7.1498E-02 | 8.2798E-02 | -5.3872E-02 | 1.5338E-02 | 0 |
| 10 | 2.9321 | -6.5708E-02 | 3.4154E-02 | -7.2035E-02 | 6.8008E-02 | -3.2882E-02 | 7.2817E-03 | 0 |
| 11 | -0.55254 | 9.8558E-02 | 4.0108E-02 | -1.131E-01 | 1.0803E-01 | -5.8706E-02 | 1.8158E-02 | -2.1764E-03 |
| 12 | 0.16007 | 9.2825E-02 | 7.4553E-03 | -4.097E-02 | 3.2192E-02 | -1.4755E-02 | 3.8475E-03 | -4.2328E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.86 | mm | 0.0354 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.62 | mm | 0.029 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.22 | mm | 0.0258 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.17 | mm | 0.0334 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.05 | mm | 0.0484 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
