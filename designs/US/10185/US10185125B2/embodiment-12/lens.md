# Miniature camera lens, 5 elements, 3.43 mm, f/2.05

- lens: US10185125B2/embodiment-12
- source: US10185125B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.43
- f_number: 2.05
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.43 mm at f/2.05, with a half field of 42.6 degrees.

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
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.508 | 0.425 | 1.545 / 56.1 | element 1, asphere |
| 2 | 4.699 | 0.051 | air | asphere |
| 3 | infinity | 0.279 | air | stop |
| 4 | -5.242 | 0.402 | 1.544 / 56 | element 2, asphere |
| 5 | -1.346 | -0.227 | air | asphere |
| 6 | infinity | 0.257 | air |  |
| 7 | -3.932 | 0.23 | 1.66 / 20.4 | element 3, asphere |
| 8 | 4.778 | 0.441 | air | asphere |
| 9 | -2.595 | 0.843 | 1.614 / 26 | element 4, asphere |
| 10 | -0.978 | 0.373 | air | asphere |
| 11 | -4.095 | 0.367 | 1.614 / 26 | element 5, asphere |
| 12 | 1.564 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.214 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.99552 | -6.8571E-02 | 1.7877E-01 | -8.5134E-01 | 1.5787E+00 | -1.5591E+00 | 5.0654E-01 | 0 |
| 2 | -22.683 | 7.3661E-03 | 7.9479E-03 | -4.23E-01 | 1.0808E+00 | -1.5928E+00 | 8.7678E-01 | 0 |
| 4 | 8.1875 | -9.9781E-03 | -5.6598E-02 | 2.1804E-02 | -5.1405E-01 | 9.9847E-01 | -7.0354E-01 | 0 |
| 5 | -3.1756 | 2.3684E-01 | -1.248E+00 | 2.5246E+00 | -3.5896E+00 | 2.9988E+00 | -1.175E+00 | 0 |
| 7 | -13.56 | -1.2656E-01 | -6.4076E-01 | 1.2979E+00 | -1.7033E+00 | 1.3054E+00 | -4.0931E-01 | 0 |
| 8 | -2.0942 | -3.7809E-01 | 4.637E-01 | -8.5211E-01 | 1.138E+00 | -8.5921E-01 | 2.9773E-01 | 0 |
| 9 | 0.88727 | -5.8146E-02 | -2.524E-02 | 2.7419E-02 | -4.0284E-01 | 7.1268E-01 | -5.4293E-01 | 1.5975E-01 |
| 10 | -0.79216 | 1.9872E-01 | -1.6609E-01 | -9.4639E-03 | 1.5877E-01 | -1.5484E-01 | 6.6089E-02 | -1.0526E-02 |
| 11 | -1.6214 | 9.4978E-02 | -3.2877E-01 | 3.1783E-01 | -1.6013E-01 | 4.469E-02 | -6.4793E-03 | 3.8045E-04 |
| 12 | -1.7177 | -2.0712E-01 | 9.2478E-02 | -2.9082E-02 | 6.2639E-03 | -9.2236E-04 | 8.1823E-05 | -3.1269E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.43 | mm | 0.0137 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.89 | mm | 0.0311 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.23 | mm | 0.0258 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.8 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
