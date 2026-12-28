# Miniature camera lens, 5 elements, 4.04 mm, f/2.25

- lens: US8488259B2/embodiment-11
- source: US8488259B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.04
- f_number: 2.25
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.04 mm at f/2.25, with a
half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.32749 | 0.621 | 1.544 / 55.9 | element 1, asphere |
| 2 | 29.1955 | -0.001 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | -19.2108 | 0.285 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.0974 | 0.185 | air | asphere |
| 6 | infinity | 0.323 | air |  |
| 7 | -6.8302 | 0.277 | 1.634 / 23.8 | element 3, asphere |
| 8 | -11.1884 | -0.21 | air | asphere |
| 9 | infinity | 0.489 | air |  |
| 10 | -2.67555 | 0.796 | 1.544 / 55.9 | element 4, asphere |
| 11 | -0.73298 | -0.765 | air | asphere |
| 12 | infinity | 0.976 | air |  |
| 13 | -1.78977 | 0.28 | 1.535 / 56.3 | element 5, asphere |
| 14 | 1.49657 | 0.7 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.75808 | 2.50361E-01 | -1.82248E-01 | 1.83046E-01 | -1.6732E-01 | 1.28441E-01 | -1.02866E-01 |
| 2 | 90 | -6.00547E-02 | 4.095E-02 | -2.70433E-03 | -8.7815E-02 | -9.44558E-03 | 3.87203E-02 |
| 4 | 90 | -3.91269E-03 | 6.82929E-02 | 2.50409E-01 | -7.88943E-01 | 9.37709E-01 | -3.74415E-01 |
| 5 | 18.6702 | 3.98079E-02 | 6.18629E-02 | 2.55389E-01 | -7.80353E-01 | 1.11077E+00 | -3.87561E-01 |
| 7 | 3.09776 | -2.20484E-01 | -1.88174E-01 | 4.71614E-01 | -6.0319E-01 | 3.38448E-01 | 0 |
| 8 | 90 | -2.0159E-01 | -1.63384E-02 | 1.05237E-01 | -1.87915E-02 | -5.3052E-04 | 0 |
| 10 | 2.47057 | -1.37556E-01 | 1.4491E-01 | -1.77657E-01 | 2.39863E-01 | -1.46287E-01 | 2.54477E-02 |
| 11 | -3.29279 | -1.58646E-01 | 1.42412E-01 | -1.01504E-01 | 5.38791E-02 | -1.57887E-02 | 1.24102E-03 |
| 13 | -14.5368 | -2.04697E-03 | -2.53166E-02 | 9.69243E-03 | -6.7811E-04 | -1.37559E-04 | 1.72861E-05 |
| 14 | -18.2726 | -5.82042E-02 | 1.43146E-02 | -5.03165E-03 | 1.21604E-03 | -1.7702E-04 | 1.17686E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.04 | mm | 0.0162 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.25 | mm | 0.042 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -28.36 | mm | 0.227 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.48 | mm | 0.0118 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
