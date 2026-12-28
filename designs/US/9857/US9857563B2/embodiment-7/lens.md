# Miniature camera lens, 6 elements, 6.59 mm, f/2.41

- lens: US9857563B2/embodiment-7
- source: US9857563B2
- example: Embodiment 7, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.59
- f_number: 2.41
- half_field_deg: 20.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image system, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.59 mm at f/2.41, with a half field of 20.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.705 | air |  |
| 2 | 1.64 | 1.254 | 1.544 / 55.9 | element 1, asphere |
| 3 | -10.021 | 0.042 | air | asphere |
| 4 | -118.838 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 5 | 5.751 | 0.252 | air | stop, asphere |
| 6 | -44.268 | 0.232 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.414 | 0.379 | air | asphere |
| 8 | -101.065 | 0.35 | 1.66 / 20.4 | element 4, asphere |
| 9 | -5.41 | 0.04 | air | asphere |
| 10 | -4.994 | 0.24 | 1.544 / 55.9 | element 5, asphere |
| 11 | 24.026 | 1.316 | air | asphere |
| 12 | -4.833 | 0.786 | 1.535 / 55.8 | element 6, asphere |
| 13 | -16.876 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.093055 | 9.1682E-07 | -9.1998E-04 | 2.5092E-03 | -1.9273E-03 | 3.96E-04 | 0 | 0 |
| 3 | 47.712 | 9.5933E-02 | -2.5379E-01 | 3.3532E-01 | -1.9939E-01 | 4.5634E-02 | 0 | 0 |
| 4 | -90 | 1.3432E-01 | -3.8822E-01 | 4.3243E-01 | -8.1553E-02 | -1.353E-01 | 6.2224E-02 | 0 |
| 5 | 13.366 | 1.3019E-01 | -2.9426E-01 | 3.3373E-01 | 4.574E-02 | -1.1224E-01 | -1.744E-02 | 0 |
| 6 | 48.848 | 6.046E-02 | -1.0782E-01 | 6.8236E-02 | 8.4542E-01 | -1.8546E+00 | 1.7123E+00 | -6.3315E-01 |
| 7 | -6.3883 | 2.1642E-03 | -1.7372E-01 | 5.5781E-01 | -6.5588E-01 | 3.3399E-01 | 0 | 0 |
| 8 | 90 | -1.0075E-01 | -3.4301E-01 | 6.4452E-01 | -1.2472E+00 | 8.7703E-01 | 0 | 0 |
| 9 | -89.284 | -5.6789E-01 | 1.5955E+00 | -3.4079E+00 | 3.5509E+00 | -1.1759E+00 | -6.7293E-01 | 4.6973E-01 |
| 10 | 21.379 | -7.1617E-01 | 2.626E+00 | -5.0644E+00 | 5.0178E+00 | -1.518E+00 | -1.0454E+00 | 6.336E-01 |
| 11 | -17.874 | -1.695E-01 | 6.4236E-01 | -1.1184E+00 | 1.1935E+00 | -7.7433E-01 | 2.7273E-01 | -3.98E-02 |
| 12 | -52.001 | -1.2888E-01 | 1.1479E-01 | -6.936E-02 | 2.8484E-02 | -6.9449E-03 | 9.0742E-04 | -4.9413E-05 |
| 13 | -35.331 | -1.1683E-01 | 7.328E-02 | -3.792E-02 | 1.3507E-02 | -3.1744E-03 | 4.4109E-04 | -2.6422E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.59 | mm | 0.0264 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.31 | mm | 0.0665 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.79 | mm | 0.0383 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.65 | mm | 0.0692 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.58 | mm | 0.0606 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.96 | mm | 0.104 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
