# Wide-angle lens, 5 elements, 1 mm, f/2

- lens: US11092776B2/example-6
- source: US11092776B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 100.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 6
aspheric surfaces. The focal length is 1 mm at f/2, with a half field of 100.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 12.9976 | 1 | 1.713 / 53.94 | element 1 |
| 3 | 2.8256 | 2.1338 | air |  |
| 4 | 3.6033 | 0.8 | 1.544 / 55.86 | element 2, asphere |
| 5 | 1.1297 | 1.4 | air | asphere |
| 6 | -11.4792 | 0.8 | 1.821 / 24.06 | element 3 |
| 7 | -3.3856 | 1.1256 | air |  |
| 8 | infinity | 0.6114 | air | stop |
| 9 | 2.4908 | 1.4606 | 1.544 / 55.86 | element 4, asphere |
| 10 | -0.7488 | 0.0581 | air | asphere |
| 11 | -0.6604 | 0.4 | 1.661 / 20.37 | element 5, asphere |
| 12 | -1.4414 | 0.5119 | air | asphere |
| 13 | infinity | 0.61 | 1.517 / 64.17 |  |
| 14 | infinity | 1.4327 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 5.842853E-03 | -7.611378E-03 | 8.252052E-04 | -3.06591E-05 | 0 | 0 | 0 |
| 5 | -1.992806 | 1.497577E-01 | -4.207712E-02 | -2.727858E-04 | 9.548386E-04 | 0 | 0 | 0 |
| 9 | 0 | -1.690291E-02 | 7.807804E-02 | -1.76685E-01 | 2.185477E-01 | -1.692386E-01 | 5.043862E-02 | 0 |
| 10 | -1.044869 | 5.339427E-01 | -3.874266E-01 | -3.756587E-01 | 8.304656E-01 | -5.676829E-01 | 1.715039E-01 | -1.811591E-02 |
| 11 | -0.9940344 | 7.236983E-01 | -8.645318E-01 | 5.117689E-01 | -8.780983E-02 | -1.289375E-02 | 3.58049E-03 | 0 |
| 12 | -0.6147027 | 1.939836E-01 | -2.077559E-01 | 2.411006E-01 | -1.563092E-01 | 5.930061E-02 | -8.858233E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 1.85 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
