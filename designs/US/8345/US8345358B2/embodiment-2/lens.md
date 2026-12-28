# Miniature camera lens, 5 elements, 5.06 mm, f/2.6

- lens: US8345358B2/embodiment-2
- source: US8345358B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: 2.6
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image-capturing optical lens
assembly". It has 5 elements and 8 aspheric surfaces. The focal length is 5.06 mm at f/2.6, with a
half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9004 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.60289 | 2.584 | air | asphere |
| 3 | 4.4743 | 0.719 | 1.544 / 55.9 | element 2, asphere |
| 4 | 27.027 | 0.063 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 5.881 | 2.861 | 1.62 / 60.3 | element 3 |
| 7 | -5.881 | 0.249 | air |  |
| 8 | -32.2581 | 0.4 | 1.634 / 23.8 | element 4, asphere |
| 9 | 3.3545 | 0.22 | air | asphere |
| 10 | 5.0118 | 1.021 | 1.544 / 55.9 | element 5, asphere |
| 11 | -8.0911 | 3 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 2.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.919767 | 7.9321E-04 | -1.11658E-03 | 1.38186E-04 | -6.70122E-06 | 0 | 0 |
| 2 | -0.914913 | 1.97695E-02 | -1.01271E-03 | 4.77678E-04 | -3.06769E-05 | 0 | 0 |
| 3 | 0 | 1.78951E-03 | 1.84376E-03 | -9.11364E-04 | 1.83308E-04 | 0 | 0 |
| 4 | -99 | -2.58009E-03 | 2.6528E-03 | -1.34106E-03 | 2.63586E-04 | 0 | 0 |
| 8 | 99 | -3.78139E-02 | 7.89218E-03 | -1.07829E-03 | -4.02626E-06 | 3.89571E-06 | -3.16608E-06 |
| 9 | -10.5548 | -8.05331E-03 | 1.25618E-03 | 3.59354E-04 | -8.84571E-05 | 0 | 0 |
| 10 | -8.78235 | 8.56318E-03 | 2.06395E-04 | -1.76958E-04 | 2.91877E-05 | 0 | 0 |
| 11 | -99 | -9.80453E-03 | 8.43274E-03 | -1.67425E-03 | 1.41778E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.06 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.74 | mm | 0.0779 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.23 | mm | 0.0418 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.77 | mm | 0.0382 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.85 | mm | 0.0468 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
