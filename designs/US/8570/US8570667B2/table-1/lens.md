# Miniature camera lens, 3 elements, 4.25 mm, f/2.85

- lens: US8570667B2/table-1
- source: US8570667B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 2.85
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
capture". It has 3 elements and 6 aspheric surfaces. The focal length is 4.25 mm at f/2.85, with a
half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | -50 | 1.334 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.61816 | 0.909 | air | asphere |
| 4 | -0.50063 | 0.347 | 1.634 / 23.8 | element 2, asphere |
| 5 | -1.01202 | 0.099 | air | asphere |
| 6 | 1.7055 | 1.041 | 1.535 / 56.3 | element 3, asphere |
| 7 | -15.944 | 1.3 | air | asphere |
| 8 | infinity | 0.4 | 1.517 / 64.2 |  |
| 9 | infinity | 1.399 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -5.53885E-02 | 4.25811E-03 | -9.18605E-02 | 1.28638E-01 | -1.82185E-01 | 1.14336E-01 | 0 |
| 3 | -0.37304 | -2.61929E-02 | 3.04015E-03 | -1.18004E-02 | 1.42707E-02 | -7.60596E-03 | 8.94358E-04 | 2.27494E-04 |
| 4 | -1.79234 | -3.2439E-02 | 4.08196E-02 | -5.68737E-03 | 2.30214E-03 | -9.40366E-04 | 6.48338E-05 | 0 |
| 5 | -2.80736 | -1.61897E-02 | 1.80374E-02 | -5.21758E-03 | -1.45671E-04 | 6.55019E-04 | -1.18596E-04 | 0 |
| 6 | -11.8904 | 1.48271E-02 | -2.47212E-03 | -8.28646E-04 | 1.28298E-04 | -3.11569E-05 | 2.43739E-06 | 0 |
| 7 | 0 | 4.11411E-02 | -4.94024E-03 | -4.33412E-04 | -1.07182E-04 | 4.94059E-05 | -3.95685E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.12 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
