# Miniature camera lens, 4 elements, 3.02 mm, f/2.05

- lens: US8274593B2/embodiment-1
- source: US8274593B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 2.05
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has
4 elements and 8 aspheric surfaces. The focal length is 3.02 mm at f/2.05, with a half field of 37.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.613 | 1.681 | 1.633 / 23.4 | element 1, asphere |
| 2 | 1.80897 | 0.565 | air | asphere |
| 3 | 5.2503 | 0.481 | 1.544 / 55.9 | element 2, asphere |
| 4 | -4.3009 | -0.08 | air | asphere |
| 5 | infinity | 1.016 | air | stop |
| 6 | 5.9714 | 1.442 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.1451 | 0.07 | air | asphere |
| 8 | 6.2637 | 0.789 | 1.633 / 23.4 | element 4, asphere |
| 9 | 1.13536 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.489 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.76838 | 1.51898E-02 | 5.53584E-04 | -1.12401E-04 | 3.67082E-05 | 6.97925E-07 | 0 |
| 2 | 0.208872 | 7.93221E-02 | 5.97215E-02 | -5.46253E-02 | 9.56046E-02 | -2.95433E-03 | 0 |
| 3 | -6.90403 | -1.75207E-02 | -7.80536E-02 | 1.13287E-01 | -1.52277E-01 | 0 | 0 |
| 4 | -5.76824 | -8.01426E-02 | -8.95492E-03 | -5.72068E-02 | -3.49583E-03 | 0 | 0 |
| 6 | -1 | 8.50819E-03 | -2.03305E-02 | 7.1797E-03 | -1.23253E-03 | -1.60548E-04 | 3.72855E-05 |
| 7 | -1.23459 | 9.38324E-02 | -7.26449E-02 | 3.58678E-02 | -1.08802E-02 | 1.5003E-03 | 0 |
| 8 | 0 | -1.2898E-01 | 4.00835E-02 | -1.71595E-02 | 5.65423E-03 | -7.01499E-04 | 0 |
| 9 | -5.27192 | -7.34751E-02 | 2.53783E-02 | -7.76618E-03 | 1.46486E-03 | -1.3026E-04 | 2.89973E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.13 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.42 | mm | 0.0354 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.33 | mm | 0.0186 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
