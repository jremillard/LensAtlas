# Miniature camera lens, 4 elements, 4.44 mm, f/2.1

- lens: US8508863B2/embodiment-3
- source: US8508863B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 2.1
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 4.44 mm at f/2.1, with a half field of 37.1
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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.07 | air | stop |
| 2 | 9.1274 | 1.037 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.6294 | 0.682 | air | asphere |
| 4 | -4.6334 | 0.456 | 1.634 / 23.8 | element 2, asphere |
| 5 | 22.6219 | 0.395 | air | asphere |
| 6 | -4.6098 | 1.666 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.32617 | 0.05 | air | asphere |
| 8 | 1.27892 | 0.481 | 1.634 / 23.8 | element 4, asphere |
| 9 | 0.7866 | 1.4 | air | asphere |
| 10 | infinity | 0.7 | 1.516 / 64.1 |  |
| 11 | infinity | 0.683 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.34803E-02 | -7.80407E-03 | 1.35116E-04 | -2.31293E-03 | 5.51024E-06 | 0 | 0 |
| 3 | 3.28429 | -2.52931E-02 | -4.93669E-03 | 3.8309E-03 | -1.27524E-03 | 3.66454E-05 | 0 | 0 |
| 4 | 0.209348 | -7.67399E-02 | 9.87266E-03 | 5.27745E-03 | -1.40575E-03 | 1.226E-04 | 0 | 0 |
| 5 | -1 | -4.10318E-02 | 1.14777E-02 | -1.37308E-03 | -1.715E-04 | 3.38734E-05 | 0 | 0 |
| 6 | -2.32351 | 4.6578E-02 | -4.93054E-02 | 3.42028E-02 | -1.56986E-02 | 4.32517E-03 | -6.5322E-04 | 4.15254E-05 |
| 7 | -3.13001 | -2.80948E-02 | 1.19639E-03 | 5.12918E-04 | -1.1106E-04 | -1.51884E-06 | 2.13851E-06 | 0 |
| 8 | -3.20157 | -1.15387E-02 | -1.10699E-04 | 1.87186E-04 | -6.68647E-06 | -8.57188E-06 | 1.64471E-06 | -9.77764E-08 |
| 9 | -2.70847 | -1.42644E-02 | 8.21676E-04 | 1.74293E-04 | -7.88799E-05 | 1.29655E-05 | -1.02611E-06 | 3.03722E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.03 | mm | 0.0482 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.19 | mm | 0.0415 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
