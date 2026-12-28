# Miniature camera lens, 5 elements, 3.1 mm, f/2.6

- lens: US8724238B2/embodiment-8
- source: US8724238B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.1
- f_number: 2.6
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Monofocal optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.1 mm at f/2.6, with a
half field of 33.6 degrees.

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
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air | stop |
| 2 | 1.304 | 0.548 | 1.544 / 55.9 | element 1, asphere |
| 3 | 58.823 | 0.083 | air | asphere |
| 4 | -5.901 | 0.323 | 1.65 / 21.4 | element 2, asphere |
| 5 | -70.771 | 0.279 | air | asphere |
| 6 | -1.878 | 0.571 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.625 | 0.169 | air | asphere |
| 8 | -0.594 | 0.259 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.957 | 0.403 | air | asphere |
| 10 | -1.251 | 0.315 | 1.544 / 55.9 | element 5, asphere |
| 11 | -38.461 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19512 | -8.7327E-03 | 7.5179E-02 | -4.1019E-01 | 6.6304E-01 | -6.1037E-01 | -1.6699E+00 | 0 |
| 3 | -1 | -3.8184E-01 | -8.3684E-02 | -7.3408E-01 | 1.3446E-01 | 1.2908E+00 | -1.2066E+00 | 0 |
| 4 | -1 | -5.5094E-01 | 3.2405E-01 | -1.5421E+00 | 1.9993E+00 | 4.0778E-01 | -4.7902E-01 | 0 |
| 5 | -20 | -2.7895E-01 | 3.3968E-01 | -5.6724E-01 | -3.0945E-01 | 1.1102E+00 | -9.8384E-01 | 0 |
| 6 | 2.2862 | -3.2312E-01 | 5.4658E-01 | -5.4372E-01 | -7.4487E-01 | -1.2634E+00 | 3.319E+00 | -2.4223E+00 |
| 7 | -0.58999 | 7.5461E-01 | -2.3044E-01 | 8.2978E-02 | 2.6113E-01 | -2.9219E-01 | 1.4871E-01 | 3.3194E-01 |
| 8 | -1.9706 | 7.0742E-01 | -9.608E-01 | 8.2171E-01 | -5.743E-01 | 2.0314E-01 | 1.5161E-01 | -2.3015E-01 |
| 9 | -1.2762 | 3.5227E-01 | -2.696E-01 | 1.9411E-01 | 4.2681E-02 | -8.4395E-02 | -4.5579E-02 | 3.6588E-02 |
| 10 | -1.4915 | 4.3533E-03 | 1.0374E-01 | -1.002E-01 | 4.5273E-02 | 2.3989E-02 | -3.0577E-02 | 7.5336E-03 |
| 11 | -1 | -8.4547E-03 | 1.1471E-02 | -2.8764E-02 | 1.4342E-02 | -1.7449E-03 | -6.0518E-04 | 1.4191E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.44 | mm | 0.0195 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.93 | mm | 0.0794 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.38 | mm | 0.019 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
