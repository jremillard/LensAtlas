# Miniature camera lens, 6 elements, 2.89 mm, f/2.3

- lens: US9256054B2/embodiment-1
- source: US9256054B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.3
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 2.89 mm at f/2.3,
with a half field of 38 degrees.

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
| 1 | 1.741 | 0.334 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.758 | 0.105 | air | asphere |
| 3 | infinity | -0.075 | air | stop |
| 4 | 1.885 | 0.295 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.656 | 0.05 | air | asphere |
| 6 | 1.796 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.323 | 0.174 | air | asphere |
| 8 | 7.094 | 0.323 | 1.53 / 55.8 | element 4, asphere |
| 9 | -4.372 | 0.324 | air | asphere |
| 10 | -2.576 | 0.259 | 1.65 / 21.4 | element 5, asphere |
| 11 | -7.597 | 0.045 | air | asphere |
| 12 | 1.204 | 0.636 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.088 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.365 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0793 | -1.0994E-01 | 3.8737E-02 | -3.28E-01 | 8.6255E-01 | -7.5958E-01 | 1.9722E-01 | 0 |
| 2 | 3.7626 | -1.825E-01 | -4.0614E-01 | 1.2286E+00 | 1.4736E-01 | -3.3833E+00 | 2.9607E+00 | 0 |
| 4 | 3.2993 | 9.0064E-02 | -3.5317E-01 | -2.086E-02 | 2.0486E+00 | -2.9764E+00 | -1.741E+00 | 0 |
| 5 | 4.3355 | -6.6253E-02 | 1.7093E-01 | -2.7167E+00 | 3.9906E+00 | 1.0922E+00 | -5.5533E+00 | 0 |
| 6 | -3.2797 | -4.4825E-01 | 8.6399E-02 | -7.497E-01 | -1.6803E+00 | 1.166E+01 | -1.0714E+01 | 0 |
| 7 | -5.0731 | -1.01E-01 | 2.5392E-01 | -2.7246E+00 | 1.0132E+01 | -1.6404E+01 | 1.103E+01 | 0 |
| 8 | 20 | 5.262E-02 | -1.7273E-01 | 1.3448E+00 | -3.2058E+00 | 4.8598E-02 | 8.4651E+00 | -8.7671E+00 |
| 9 | -23.82 | 3.4607E-02 | -6.6624E-01 | 2.695E+00 | -5.0376E+00 | 5.1401E+00 | -2.1425E+00 | 0 |
| 10 | -32.13 | 4.9441E-01 | -2.5936E+00 | 8.4587E+00 | -2.2535E+01 | 3.7891E+01 | -3.4686E+01 | 1.2786E+01 |
| 11 | -20.902 | -3.9135E-01 | 1.8778E+00 | -5.5956E+00 | 9.0074E+00 | -8.106E+00 | 3.7738E+00 | -7.0305E-01 |
| 12 | -19.879 | -5.4184E-01 | 3.0393E-01 | -6.4734E-02 | 2.7649E-03 | 5.5503E-03 | 4.1216E-04 | -1.1145E-03 |
| 13 | -5.5046 | -2.492E-01 | 1.5074E-01 | -6.0984E-02 | 8.7002E-03 | 4.8607E-04 | -1.2407E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.92 | mm | 0.0634 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.61 | mm | 0.0449 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.79 | mm | 0.0783 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.15 | mm | 0.0412 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.12 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 23.2 | mm | 0.186 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
