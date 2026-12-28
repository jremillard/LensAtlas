# Miniature camera lens, 4 elements, 3.38 mm, f/2.8

- lens: US8314999B1/embodiment-1
- source: US8314999B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 2.8
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.38 mm at f/2.8, with a half field
of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.088 | air | stop |
| 2 | 1.26407 | 0.491 | 1.544 / 55.9 | element 1, asphere |
| 3 | -529.4469 | 0.063 | air | asphere |
| 4 | -374.2676 | 0.399 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.1152 | 0.612 | air | asphere |
| 6 | 6.096 | 0.578 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.80556 | 0.134 | air | asphere |
| 8 | 1.08879 | 0.565 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.31359 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.164 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.76182 | 1.85855E-01 | -1.45442E-01 | -1.80787E-01 | -2.01145E-01 | 9.287E-01 | -1.48356E+00 | -1.63971E+00 |
| 3 | -1 | -3.48226E-01 | 1.55618E-01 | 1.27383E-02 | -3.11911E-01 | -1.01008E-01 | 1.83154E-01 | -1.89123E+00 |
| 4 | -1 | -2.79538E-01 | 3.93039E-01 | -4.70498E-03 | 3.22318E-01 | -2.57407E-01 | -2.11174E+00 | 1.92789E+00 |
| 5 | 5.51384 | -1.89453E-03 | 2.77845E-01 | 5.96355E-02 | -2.04069E-01 | 9.88271E-02 | 1.73591E+00 | -2.3897E+00 |
| 6 | 11.7818 | -3.3228E-02 | -2.74686E-01 | 3.27609E-01 | -2.04789E-01 | 0 | 0 | 0 |
| 7 | -16.6 | -7.41522E-02 | 3.37926E-02 | -3.22489E-02 | 1.31327E-02 | -3.66167E-03 | 4.55525E-04 | 0 |
| 8 | -0.773387 | -6.19342E-01 | 5.17309E-01 | -3.45146E-01 | 1.23394E-01 | -2.06567E-02 | 1.26043E-03 | 0 |
| 9 | -1.0173 | -3.67362E-01 | 2.30009E-01 | -1.10388E-01 | 2.84623E-02 | -4.15664E-03 | 3.26165E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.32 | mm | 0.0186 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.87 | mm | 0.039 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.95 | mm | 0.0396 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
