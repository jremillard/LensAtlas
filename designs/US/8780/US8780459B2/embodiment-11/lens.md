# Miniature camera lens, 5 elements, 2.98 mm, f/2.4

- lens: US8780459B2/embodiment-11
- source: US8780459B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.4
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical imaging lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.98 mm at f/2.4, with a half field
of 42.2 degrees.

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
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop |
| 2 | 2.909 | 0.403 | 1.569 / 56.1 | element 1, asphere |
| 3 | 4.357 | 0.06 | air | asphere |
| 4 | 2.518 | 0.484 | 1.543 / 56.5 | element 2, asphere |
| 5 | -44.444 | 0.289 | air | asphere |
| 6 | 11.547 | 0.253 | 1.634 / 23.8 | element 3, asphere |
| 7 | 3.298 | 0.342 | air | asphere |
| 8 | -2.116 | 0.674 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.854 | 0.061 | air | asphere |
| 10 | 2.254 | 0.682 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.817 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.204 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -38.4 | 1.1242E-01 | -4.0906E-01 | 5.9949E-01 | -8.2047E-01 | 3.9776E-01 | -3.2414E-02 |
| 3 | -1 | -2.9642E-01 | -2.9212E-02 | -2.7431E-01 | 5.0119E-01 | -2.2325E-01 | 1.1862E-01 |
| 4 | -5.182 | -1.7417E-01 | -1.1832E-01 | 2.2519E-02 | -4.8501E-01 | 8.7918E-01 | -3.3908E-01 |
| 5 | -1 | -1.2281E-01 | -1.4618E-01 | 1.4674E-01 | -6.0701E-01 | 6.6974E-01 | -2.3052E-01 |
| 6 | -50 | -4.0489E-01 | -9.9765E-02 | -1.9481E-01 | 6.5524E-01 | -3.0822E-01 | 0 |
| 7 | -1.7053 | -1.4886E-01 | -1.1114E-01 | 1.7294E-01 | -3.1104E-02 | -1.5487E-02 | 0 |
| 8 | -2.0583 | 1.0631E-01 | 2.8015E-02 | -2.5787E-01 | 2.638E-01 | -1.1441E-01 | 1.7851E-02 |
| 9 | -2.4792 | -1.7748E-01 | 1.9885E-01 | -1.7516E-01 | 7.0287E-02 | 8.3272E-03 | -6.0386E-03 |
| 10 | -2.0269 | -6.667E-02 | 1.7253E-03 | 6.5008E-03 | -1.2044E-03 | -8.8583E-05 | 2.5866E-05 |
| 11 | -4.2237 | -7.7485E-02 | 3.2508E-02 | -1.0065E-02 | 1.773E-03 | -1.5936E-04 | 5.2894E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.97 | mm | 0.112 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.37 | mm | 0.059 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.89 | mm | 0.0231 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
