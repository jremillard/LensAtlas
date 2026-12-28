# Miniature camera lens, 3 elements, 3.04 mm, f/3.2

- lens: US7564635B1/embodiment-2
- source: US7564635B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 3.2
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 3 elements and 6 aspheric surfaces. The focal length is 3.04 mm at f/3.2, with
a half field of 28.9 degrees.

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
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop |
| 2 | 1.27257 | 0.355 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.72255 | 0.692 | air | asphere |
| 4 | -1.35999 | 0.424 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.24471 | 0.05 | air | asphere |
| 6 | 1.04656 | 0.35 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.95836 | 0.8 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.1 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.401 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.389305 | 6.14447E-02 | 7.71456E-02 | -1.13448E-02 | 0 | 0 |
| 3 | 20.8228 | -1.07163E-03 | -5.47057E-01 | 2.93527E+00 | -9.1934E+00 | 0 |
| 4 | -0.378636 | 3.70316E-01 | 1.42616E-01 | -2.20086E+00 | 5.62154E+00 | -4.81422E+00 |
| 5 | -2.89933 | 6.58893E-02 | -4.88203E-03 | -2.83119E-02 | 3.78583E-01 | -3.71796E-01 |
| 6 | -1.29472 | -2.76837E-01 | 3.34275E-02 | -1.2731E-04 | 4.82019E-02 | -6.91957E-02 |
| 7 | -1.91756 | -2.50759E-01 | 1.03315E-01 | -4.4082E-02 | 1.64415E-03 | -1.82834E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.04 | mm | 0.0323 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.75 | mm | 0.094 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 52.46 | mm | 0.42 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
