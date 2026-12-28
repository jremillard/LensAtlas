# Miniature camera lens, 5 elements, 3.25 mm, f/2.2

- lens: US8913329B1/embodiment-3
- source: US8913329B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.25
- f_number: 2.2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 3.25 mm at f/2.2, with a half field of 38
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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.128 | 0.446 | 1.544 / 55.9 | element 1, asphere |
| 2 | -30.806 | 0.068 | air | asphere |
| 3 | infinity | 0.233 | air | stop |
| 4 | -4.069 | 0.364 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.974 | 0.117 | air | asphere |
| 6 | 11.707 | 0.283 | 1.65 / 21.4 | element 3, asphere |
| 7 | 4.382 | 0.199 | air | asphere |
| 8 | -1.767 | 0.791 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.675 | 0.162 | air | asphere |
| 10 | 22.188 | 0.449 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.91 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.693 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20.841 | 2.2824E-01 | -3.7497E-01 | 4.1075E-01 | -3.0651E-01 | 2.2359E-02 | 2.6592E-02 | 0 |
| 2 | -5.192 | -2.5448E-02 | 3.0018E-02 | -3.1125E-01 | 5.1384E-01 | -5.3873E-01 | 2.4287E-01 | 0 |
| 4 | -10.873 | 5.3586E-02 | -2.0893E-01 | 2.1218E-01 | -6.864E-01 | 8.5507E-01 | -4.7358E-01 | 0 |
| 5 | 18.472 | -2.4314E-01 | 7.5077E-02 | 2.0868E-02 | -8.3006E-01 | 1.8528E+00 | -8.5226E-01 | 0 |
| 6 | 19.694 | -8.48E-01 | 9.8361E-01 | -3.6464E+00 | 6.57E+00 | -3.5737E+00 | 0 | 0 |
| 7 | -30 | -3.3416E-01 | -3.953E-01 | 2.3288E+00 | -5.5349E+00 | 7.1043E+00 | -4.4549E+00 | 1.0429E+00 |
| 8 | -30 | -4.8026E-01 | 8.3678E-01 | -8.573E-01 | 3.6383E-01 | 2.4293E-01 | -2.0951E-01 | 0 |
| 9 | -3.1873 | -3.7557E-01 | 4.8832E-01 | -6.0223E-01 | 5.7412E-01 | -2.3988E-01 | 3.4206E-02 | 0 |
| 10 | -1 | -1.594E-01 | 1.1165E-01 | -6.8175E-02 | 2.4378E-02 | -4.3567E-03 | 3.5739E-04 | 0 |
| 11 | -7.3605 | -1.4198E-01 | 9.4715E-02 | -4.822E-02 | 1.4521E-02 | -2.3596E-03 | 1.567E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.25 | mm | 0.013 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.68 | mm | 0.0294 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 133.03 | mm | 1.06 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.94 | mm | 0.0875 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.79 | mm | 0.0143 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
