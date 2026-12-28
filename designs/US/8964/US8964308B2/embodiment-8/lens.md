# Miniature camera lens, 5 elements, 3.6 mm, f/2.35

- lens: US8964308B2/embodiment-8
- source: US8964308B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.35
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.6 mm at f/2.35, with a
half field of 37.7 degrees.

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
| 1 | infinity | 0.059 | air | stop |
| 2 | 9.275 | 0.725 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.475 | 0.161 | air | asphere |
| 4 | -88.246 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.726 | 0.606 | air | asphere |
| 6 | -4.805 | 0.336 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.207 | 0.299 | air | asphere |
| 8 | -0.842 | 0.28 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.074 | 0.244 | air | asphere |
| 10 | 1.257 | 0.774 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.01 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.442 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -121.68 | -9.5857E-02 | -9.8958E-02 | 3.3906E-02 | -1.8083E-01 | 1.448E-01 | -1.3863E-01 | 0 |
| 3 | -5.5603 | -2.024E-01 | 5.3936E-02 | -2.8488E-02 | -4.9159E-02 | 3.1936E-02 | -1.6681E-02 | 0 |
| 4 | -70 | -9.1497E-02 | 1.0485E-01 | 1.8562E-02 | -8.6325E-02 | 7.1649E-02 | -1.953E-02 | 0 |
| 5 | -21.614 | -3.4937E-02 | -3.6002E-02 | 1.51E-01 | -2.3386E-01 | 1.7714E-01 | -4.9026E-02 | 0 |
| 6 | 2.5456 | -8.4214E-02 | -3.1043E-02 | -2.315E-02 | -9.2492E-03 | 1.1786E-02 | 6.4189E-02 | -3.6022E-02 |
| 7 | 0.99587 | -2.1545E-02 | -4.5346E-02 | 1.6013E-02 | 2.9007E-02 | -4.0996E-03 | -1.054E-03 | -1.365E-03 |
| 8 | -3.7273 | -7.0893E-02 | -3.1656E-02 | 1.1936E-01 | -4.5932E-02 | -5.8174E-03 | 2.5209E-03 | -1.2539E-04 |
| 9 | -0.67294 | 1.3927E-01 | -4.4925E-02 | 1.8851E-02 | 9.8061E-03 | -2.4598E-03 | -2.3296E-03 | 6.9976E-04 |
| 10 | -6.9501 | -9.7446E-02 | 5.8478E-02 | -4.4276E-02 | 2.1311E-02 | -5.7668E-03 | 8.3599E-04 | -5.1704E-05 |
| 11 | -4.4237 | -4.8431E-02 | 1.9535E-02 | -8.3297E-03 | 2.2992E-03 | -3.7937E-04 | 3.4229E-05 | -1.3239E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.07 | mm | 0.0326 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.18 | mm | 0.0574 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.47 | mm | 0.0918 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 106.65 | mm | 0.853 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 104.238): element is nearly afocal; the printed
  rounded radii give 104.2, within their rounding of 106.65.
