# Miniature camera lens, 4 elements, 2.98 mm, f/2.86

- lens: US8405919B2/embodiment-6
- source: US8405919B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.86
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.98 mm at f/2.86, with a half field
of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9143 | 0.357 | 1.514 / 56.8 | element 1, asphere |
| 2 | 9.4396 | 0.075 | air | asphere |
| 3 | infinity | 0.354 | air | stop |
| 4 | 2.13252 | 0.252 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.11886 | 0.601 | air | asphere |
| 6 | 15.3846 | 0.769 | 1.535 / 56.3 | element 3, asphere |
| 7 | -0.64574 | 0.122 | air | asphere |
| 8 | -2.39782 | 0.243 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.74513 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.088 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.21984 | -3.53189E-02 | -7.65708E-02 | -2.02192E-02 | -7.83938E-02 | 2.77381E-02 | 0 |
| 2 | -21.0306 | -1.41449E-01 | -5.6654E-02 | -9.7241E-02 | 3.27348E-01 | -3.25429E-01 | 0 |
| 4 | 4.64291 | -2.82662E-01 | -3.45769E-02 | -1.89225E-01 | 1.4236E-01 | -6.46968E-03 | 1.02628E-01 |
| 5 | 3.5343 | -1.97103E-01 | -1.06744E-01 | -1.05156E-02 | 7.56033E-02 | -1.39203E-01 | 1.45291E-01 |
| 6 | -6.61041 | -7.76928E-02 | -1.51394E-02 | 1.71739E-01 | -2.07581E-01 | 7.11239E-02 | -2.81237E-03 |
| 7 | -4.20542 | -2.14311E-01 | 1.00177E-01 | 8.17248E-02 | -6.08849E-02 | 1.9602E-02 | -4.66134E-03 |
| 8 | -0.97794 | -2.19714E-01 | 1.22943E-01 | -1.23235E-03 | -2.73884E-03 | 2.08879E-04 | -7.99322E-04 |
| 9 | -8.60297 | -1.47805E-01 | 7.80997E-02 | -3.1474E-02 | 6.45014E-03 | -3.3809E-04 | -5.13843E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 110.51 | mm | 0.884 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.18 | mm | 0.00944 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.02 | mm | 0.00816 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
