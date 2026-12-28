# Miniature camera lens, 4 elements, 3.06 mm, f/2.5

- lens: US8576503B2/embodiment-2
- source: US8576503B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.06
- f_number: 2.5
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.06 mm at f/2.5, with a
half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.31588 | 0.488 | 1.535 / 56.3 | element 1, asphere |
| 2 | 7.4471 | 0.048 | air | asphere |
| 3 | infinity | 0.202 | air | stop |
| 4 | -11.8502 | 0.446 | 1.65 / 21.4 | element 2, asphere |
| 5 | 6.9971 | 0.319 | air | asphere |
| 6 | -1.24624 | 0.412 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.94439 | 0.05 | air | asphere |
| 8 | 1.03494 | 0.914 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.34273 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.376 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.655534 | 7.30994E-02 | -1.06143E-01 | 5.13352E-01 | -6.54489E-01 | -1.20291E-03 |
| 2 | -1 | 2.81554E-02 | -2.66434E-01 | 4.4627E-01 | -8.65305E-01 | -1.66703E-06 |
| 4 | -244.32 | -6.908E-02 | -5.56765E-01 | 1.1193E+00 | -1.76086E+00 | -1.69531E-06 |
| 5 | 5 | 1.55699E-01 | -5.62083E-01 | 9.05773E-01 | -1.0043E+00 | 4.16787E-01 |
| 6 | -20.0063 | -7.36823E-02 | -2.94532E-02 | 4.92176E-02 | -2.53719E-03 | -1.14142E-01 |
| 7 | 2.20896 | -3.32411E-01 | 4.77544E-01 | -2.87099E-01 | 1.18561E-01 | 6.33689E-02 |
| 8 | -8.52872 | -2.47385E-01 | 1.45925E-01 | -3.55169E-02 | 3.13599E-03 | 0 |
| 9 | -3.3259 | -1.6613E-01 | 7.89604E-02 | -2.87426E-02 | 5.74183E-03 | -4.80494E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06 | mm | 0.0122 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.71 | mm | 0.0537 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.17 | mm | 0.0654 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.15 | mm | 0.0332 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
