# Miniature camera lens, 5 elements, 2.83 mm, f/1.7

- lens: US8717687B2/embodiment-3
- source: US8717687B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 1.7
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.83 mm at f/1.7, with a half field of 37.7
degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.74874 | 0.587 | 1.544 / 55.9 | element 1, asphere |
| 3 | -39.1422 | 0.171 | air | asphere |
| 4 | -84.7458 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.5216 | 0.151 | air | asphere |
| 6 | 2.92082 | 0.504 | 1.544 / 55.9 | element 3, asphere |
| 7 | -66.3872 | 0.298 | air | asphere |
| 8 | -3.5375 | 0.547 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.70513 | -0.4 | air | asphere |
| 10 | infinity | 0.45 | air |  |
| 11 | -7.2519 | 0.585 | 1.544 / 55.9 | element 5, asphere |
| 12 | 0.82145 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.604815 | -3.82623E-02 | 1.26531E-01 | -5.11512E-01 | 7.25463E-01 | -4.01449E-01 | -1.04086E-01 | 8.36022E-04 |
| 3 | -1 | -4.20449E-02 | -1.51059E-01 | 1.93053E-01 | -5.40516E-01 | 7.46197E-01 | -8.59676E-01 | 4.67095E-01 |
| 4 | -99 | -2.35141E-01 | 1.47309E-01 | -4.73436E-01 | 8.7969E-01 | -1.40112E+00 | 9.04333E-01 | 4.48389E-03 |
| 5 | -10.0577 | -1.69189E-01 | 2.29841E-01 | -3.24452E-01 | 2.00923E-01 | -5.16096E-02 | -5.30956E-02 | 3.82126E-02 |
| 6 | -59.1408 | 1.14714E-01 | -2.69397E-01 | 2.00987E-01 | -2.78277E-02 | -7.98312E-02 | -8.39974E-03 | 2.02454E-02 |
| 7 | -1 | -1.87705E-01 | 4.67567E-01 | -7.96146E-01 | 5.12053E-01 | -1.15537E-02 | -1.98649E-01 | 8.54029E-02 |
| 8 | 3.08574 | -3.13909E-01 | 6.07777E-01 | -5.36256E-01 | 1.85898E-01 | -4.80814E-02 | -1.39128E-02 | 1.05122E-02 |
| 9 | -3.30078 | -2.34513E-01 | 2.35025E-01 | -3.21869E-02 | -3.98502E-02 | 7.80305E-03 | 1.79917E-03 | 1.52991E-03 |
| 11 | -1 | 9.37372E-03 | -8.06616E-02 | 4.7452E-02 | -1.47005E-02 | 3.07384E-03 | -8.67422E-04 | 2.50982E-04 |
| 12 | -5.74694 | -8.52106E-02 | 3.82691E-02 | -1.37404E-02 | 2.58645E-03 | -2.9626E-04 | 1.77974E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.82 | mm | 0.0306 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.15 | mm | 0.0412 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.32 | mm | 0.0106 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
