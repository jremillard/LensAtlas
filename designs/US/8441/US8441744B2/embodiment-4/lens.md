# Miniature camera lens, 4 elements, 4.33 mm, f/2.5

- lens: US8441744B2/embodiment-4
- source: US8441744B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.33
- f_number: 2.5
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
4 elements and 8 aspheric surfaces. The focal length is 4.33 mm at f/2.5, with a half field of 37.1
degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8404 | 0.419 | 1.544 / 55.9 | element 1, asphere |
| 2 | -6.3054 | -0.085 | air | asphere |
| 3 | infinity | 0.228 | air | stop |
| 4 | 81.9672 | 0.573 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.8063 | 0.574 | air | asphere |
| 6 | -0.6693 | 0.483 | 1.634 / 23.8 | element 3, asphere |
| 7 | -1.2761 | 0.406 | air | asphere |
| 8 | 2.16034 | 1.35 | 1.543 / 56.5 | element 4, asphere |
| 9 | 11.7092 | 1 | air | asphere |
| 10 | infinity | 0.4 | 1.516 / 64.1 |  |
| 11 | infinity | 0.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -8.36401E-02 | -1.65856E-02 | -5.80485E-02 | -2.19445E-02 | 1.97261E-02 | 0 | 0 |
| 2 | 20.8532 | -1.32167E-02 | -7.59235E-02 | -4.02171E-02 | 3.55208E-02 | 0 | 0 | 0 |
| 4 | -1 | 1.13295E-01 | -3.28605E-02 | -8.47061E-02 | 9.98757E-02 | -2.84446E-02 | 0 | 0 |
| 5 | -38.2173 | -1.47887E-02 | -1.55913E-02 | -6.82241E-02 | 1.98242E-02 | -7.95527E-03 | 1.29402E-02 | 0 |
| 6 | -1.95347 | -1.87789E-01 | 1.28567E-01 | -9.73907E-04 | -3.20033E-02 | 1.28878E-02 | 0 | 0 |
| 7 | -1.01089 | 4.69178E-02 | 2.02097E-02 | 1.79616E-02 | 1.40435E-03 | -2.7962E-03 | -1.58698E-04 | 0 |
| 8 | -8.32395 | -6.7684E-03 | 2.54808E-03 | -6.335E-04 | 1.05767E-04 | -1.01653E-05 | 5.098E-07 | -1.21534E-08 |
| 9 | -1 | -1.47002E-02 | 2.1797E-03 | -2.54821E-04 | 1.23322E-05 | -5.98197E-07 | 1.70449E-07 | -1.38059E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.33 | mm | 0.0173 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.45 | mm | 0.0356 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.36 | mm | 0.0669 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.21 | mm | 0.0257 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.64 | mm | 0.0371 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
