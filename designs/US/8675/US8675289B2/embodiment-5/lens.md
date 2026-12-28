# Miniature camera lens, 5 elements, 3.01 mm, f/2.5

- lens: US8675289B2/embodiment-5
- source: US8675289B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- f_number: 2.5
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.01 mm at f/2.5, with a
half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.64443 | 0.404 | 1.544 / 55.9 | element 1, asphere |
| 2 | 13.1204 | 0.024 | air | asphere |
| 3 | infinity | 0.204 | air | stop |
| 4 | 5.535 | 0.296 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.62881 | 0.093 | air | asphere |
| 6 | 4.6984 | 0.571 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.50333 | 0.354 | air | asphere |
| 8 | -0.69288 | 0.317 | 1.583 / 30.2 | element 4, asphere |
| 9 | -0.74657 | 0.03 | air | asphere |
| 10 | 2.72391 | 0.668 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.97191 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.342 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.653179 | -1.78939E-02 | 1.80327E-01 | -8.62223E-01 | 1.73901E+00 | -1.68947E+00 | 8.21145E-02 | 0 |
| 2 | -1 | -1.30082E-01 | 3.93518E-02 | -2.17746E-01 | 4.34472E-01 | -1.06898E+00 | -1.29541E-01 | 0 |
| 4 | -6.56052 | -5.14353E-01 | 5.92991E-01 | -1.54483E+00 | 1.91358E+00 | -1.21658E+00 | 7.48571E-02 | 0 |
| 5 | -10.6334 | -2.48468E-01 | 3.37723E-01 | -4.22465E-01 | -3.9019E-02 | -5.20678E-04 | 5.49388E-02 | 0 |
| 6 | 3 | -1.70239E-01 | 1.31243E-01 | 5.44505E-01 | -5.4884E-01 | -1.51302E+00 | 2.97235E+00 | -1.60448E+00 |
| 7 | 1.42357 | -2.18114E-02 | 6.15018E-02 | 5.8983E-02 | 6.02992E-01 | -4.78116E-01 | 5.13445E-02 | 0 |
| 8 | -1.92755 | 1.60959E-01 | -8.50533E-01 | 1.40544E+00 | -1.07686E+00 | 1.07551E-01 | 3.70607E-01 | -2.8515E-01 |
| 9 | -0.728079 | 4.71774E-01 | -4.20002E-01 | 1.34882E-01 | 2.06944E-01 | -1.19327E-01 | -1.32807E-01 | 1.14029E-01 |
| 10 | -30 | -2.55979E-01 | 5.36606E-02 | -3.94013E-02 | 5.81383E-03 | -2.7375E-03 | -1.67054E-03 | 4.46742E-03 |
| 11 | -6.93689 | -1.1765E-01 | 5.36309E-02 | -2.5391E-02 | 6.67641E-03 | -1.01385E-03 | 7.49944E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.012 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.75 | mm | 0.03 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.05 | mm | 0.112 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.26 | mm | 0.0261 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
