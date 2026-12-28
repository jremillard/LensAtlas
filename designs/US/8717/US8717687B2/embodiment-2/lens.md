# Miniature camera lens, 5 elements, 2.8 mm, f/1.7

- lens: US8717687B2/embodiment-2
- source: US8717687B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 1.7
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.8 mm at f/1.7, with a half field of 38.4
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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.146 | air | stop |
| 2 | 1.90474 | 0.49 | 1.544 / 55.9 | element 1, asphere |
| 3 | -50.9961 | 0.19 | air | asphere |
| 4 | 11.5161 | 0.223 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.43482 | 0.234 | air | asphere |
| 6 | 3.3445 | 0.458 | 1.544 / 55.9 | element 3, asphere |
| 7 | 17.5114 | 0.338 | air | asphere |
| 8 | -4.8229 | 0.547 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.74563 | -0.3 | air | asphere |
| 10 | infinity | 0.35 | air |  |
| 11 | 42.673 | 0.558 | 1.544 / 55.9 | element 5, asphere |
| 12 | 0.79039 | 0.55 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.648797 | -3.91461E-02 | 1.33926E-01 | -4.85946E-01 | 6.18354E-01 | -3.2539E-01 | -1.03504E-01 | 8.36403E-04 |
| 3 | -1 | -3.59083E-02 | -1.06861E-01 | 1.69335E-01 | -5.50948E-01 | 7.46213E-01 | -8.59983E-01 | 4.67095E-01 |
| 4 | 10 | -2.25174E-01 | 1.67527E-01 | -4.73179E-01 | 8.75943E-01 | -1.43541E+00 | 9.04493E-01 | 4.48419E-03 |
| 5 | -7.69868 | -1.68709E-01 | 2.22579E-01 | -3.32477E-01 | 2.03061E-01 | -4.51618E-02 | -4.87941E-02 | 3.41957E-02 |
| 6 | -90 | 1.04847E-01 | -2.77195E-01 | 2.07926E-01 | -2.25545E-02 | -8.58331E-02 | -1.26123E-02 | 3.33001E-02 |
| 7 | -1 | -2.02865E-01 | 4.5588E-01 | -7.91893E-01 | 5.20028E-01 | -4.24511E-03 | -1.95121E-01 | 8.0654E-02 |
| 8 | 0.827199 | -3.04917E-01 | 5.93518E-01 | -5.2485E-01 | 2.02257E-01 | -3.93834E-02 | -1.35937E-02 | 7.51448E-03 |
| 9 | -3.54748 | -2.13264E-01 | 2.3432E-01 | -2.76726E-02 | -3.82926E-02 | 6.53974E-03 | 5.03825E-04 | 8.14022E-04 |
| 11 | -1 | 2.91291E-02 | -8.27293E-02 | 4.83554E-02 | -1.3779E-02 | 3.27834E-03 | -9.81351E-04 | 1.4303E-04 |
| 12 | -4.95114 | -6.55143E-02 | 2.72166E-02 | -9.92094E-03 | 2.23507E-03 | -3.06454E-04 | 1.65711E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.39 | mm | 0.0271 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.51 | mm | 0.0601 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.49 | mm | 0.0119 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
