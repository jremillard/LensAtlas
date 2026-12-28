# Miniature camera lens, 5 elements, 3.9 mm, f/2.05

- lens: US10539804B2/embodiment-1
- source: US10539804B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.05
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, camera
module and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.9
mm at f/2.05, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.351 | air | stop |
| 2 | 1.434 | 0.627 | 1.545 / 56.1 | element 1, asphere |
| 3 | 7.017 | 0.075 | air | asphere |
| 4 | 11.905 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.23 | 0.176 | air | asphere |
| 6 | infinity | 0.173 | air |  |
| 7 | 25.368 | 0.334 | 1.566 / 37.4 | element 3, asphere |
| 8 | -200 | 0.504 | air | asphere |
| 9 | -6.63 | 0.551 | 1.544 / 56 | element 4, asphere |
| 10 | -1.377 | 0.533 | air | asphere |
| 11 | -2.599 | 0.34 | 1.544 / 56 | element 5, asphere |
| 12 | 2.444 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.087708 | 4.2185E-03 | -1.0722E-02 | 1.0134E-01 | -2.8109E-01 | 3.3367E-01 | -1.59E-01 | 0 |
| 3 | -42.074 | -1.6384E-01 | 2.8299E-01 | -2.0133E-01 | -4.0737E-03 | 7.7646E-03 | 0 | 0 |
| 4 | 7.9293 | -2.6008E-01 | 6.6482E-01 | -6.7146E-01 | 3.0151E-01 | -4.2762E-02 | 0 | 0 |
| 5 | -7.0051 | -9.3578E-02 | 4.6345E-01 | -4.0513E-01 | 1.165E-01 | 1.0293E-01 | 0 | 0 |
| 7 | 48.844 | -2.2593E-01 | -7.7557E-02 | 3.132E-01 | -6.2329E-01 | 3.7296E-01 | 0 | 0 |
| 8 | -99 | -1.9162E-01 | 4.9255E-02 | -2.6034E-01 | 4.9982E-01 | -5.0712E-01 | 2.1081E-01 | 0 |
| 9 | -18.68 | -5.7622E-02 | -1.3742E-02 | 5.1328E-03 | -3.1514E-02 | 2.7153E-02 | -5.7762E-03 | 0 |
| 10 | -6.867 | -1.9899E-01 | 2.6722E-01 | -2.6995E-01 | 1.8174E-01 | -6.9834E-02 | 1.395E-02 | -1.1346E-03 |
| 11 | -5.0992 | -1.025E-01 | 6.5106E-02 | -2.1488E-02 | 4.9743E-03 | -7.6675E-04 | 6.7745E-05 | -2.5483E-06 |
| 12 | -17.75 | -7.401E-02 | 3.3794E-02 | -1.1982E-02 | 2.6579E-03 | -3.735E-04 | 3.0931E-05 | -1.1185E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.79 | mm | 0.0543 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 39.79 | mm | 0.318 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.26 | mm | 0.0181 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
