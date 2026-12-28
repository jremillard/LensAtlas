# Miniature camera lens, 5 elements, 2.9 mm, f/2.55

- lens: US8917458B2/embodiment-8
- source: US8917458B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.55
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.9 mm at f/2.55, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.033 | air | stop |
| 2 | 1.95229 | 0.473 | 1.544 / 55.9 | element 1, asphere |
| 3 | -13.8055 | 0.257 | air | asphere |
| 4 | -10.9132 | 0.275 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.4703 | 0.157 | air | asphere |
| 6 | -90.9091 | 0.59 | 1.544 / 55.9 | element 3, asphere |
| 7 | -15.1667 | 0.242 | air | asphere |
| 8 | 3.3014 | 0.399 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.14089 | 0.243 | air | asphere |
| 10 | 10.7185 | 0.364 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.82182 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -11.9689 | 1.68698E-01 | -3.62662E-01 | 5.27735E-01 | -1.01535E+00 | -9.42319E-02 | -1.65949E-02 |
| 3 | -1 | -1.54213E-01 | -2.9706E-01 | 2.46864E-01 | -7.04759E-01 | -5.79924E-03 | -6.6585E-02 |
| 4 | -1 | -3.72191E-01 | -1.54595E-01 | -2.69726E-01 | -3.72009E-01 | 8.66233E-01 | -2.28404E-01 |
| 5 | -22.9578 | -1.3277E-01 | -1.18651E-01 | 2.40063E-01 | -4.39629E-01 | 3.9619E-01 | -1.23711E-01 |
| 6 | -20 | -1.04936E-01 | -9.88618E-02 | 2.57453E-01 | -3.59476E-01 | 2.63216E-01 | -4.74738E-02 |
| 7 | 3 | -3.87786E-01 | -2.49915E-02 | 1.51722E-01 | -6.93776E-02 | 3.69063E-02 | 2.43085E-03 |
| 8 | -16.2772 | -8.39686E-02 | 4.33424E-02 | -2.17465E-01 | 3.07454E-01 | -1.68398E-01 | 3.18081E-02 |
| 9 | -5.78105 | 8.96819E-02 | 1.10405E-01 | -1.37331E-01 | 6.25123E-02 | -1.70933E-02 | 2.72283E-03 |
| 10 | -1 | -1.74388E-01 | 6.28978E-02 | 2.77485E-02 | -1.75951E-02 | -4.00917E-03 | 2.17286E-03 |
| 11 | -4.40079 | -1.32496E-01 | 5.8388E-02 | -1.72388E-02 | 3.24052E-03 | -5.96251E-04 | 5.58231E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.08 | mm | 0.0326 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 33.36 | mm | 0.267 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.61 | mm | 0.0129 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.66 | mm | 0.0133 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
