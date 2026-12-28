# Miniature camera lens, 5 elements, 3.58 mm, f/2.27

- lens: US8456758B1/embodiment-11
- source: US8456758B1
- example: Embodiment 11, TABLE-US-00040 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.58
- f_number: 2.27
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.58 mm at f/2.27, with a half field
of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.46014 | 0.582 | 1.544 / 55.9 | element 1, asphere |
| 2 | -10.6189 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | -2.76206 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | -100 | 0.239 | air | asphere |
| 6 | 5.6713 | 0.23 | 1.64 / 23.3 | element 3, asphere |
| 7 | 7.2401 | 0.563 | air | asphere |
| 8 | -3.421 | 0.597 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.97396 | 0.356 | air | asphere |
| 10 | -2.56681 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.58362 | 0.5 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.13382 | 2.43795E-01 | -2.71304E-01 | 1.71366E-01 | -8.48216E-02 | -1.29887E-01 | 1.02524E-01 | 0 |
| 2 | 47.4432 | -5.31192E-03 | -2.24249E-02 | -1.06664E-01 | 2.74202E-01 | -3.23107E-01 | 1.5497E-01 | 0 |
| 4 | -28.0562 | 1.48586E-01 | 2.28618E-02 | 2.49573E-02 | -1.49674E-01 | 4.78646E-01 | -2.7541E-01 | 0 |
| 5 | -90 | 2.32583E-01 | -1.2682E-01 | 1.36938E-01 | -1.30887E-01 | 3.91225E-02 | -6.98336E-02 | 0 |
| 6 | 27.7851 | -3.68376E-01 | 2.35547E-01 | -1.20067E+00 | 1.93917E+00 | -1.44147E+00 | 3.3133E-12 | 0 |
| 7 | 19.5015 | -2.63373E-01 | 1.54157E-01 | -6.09801E-01 | 1.11132E+00 | -1.00385E+00 | 3.71133E-01 | 1.02776E-01 |
| 8 | -67.3108 | -2.45404E-01 | 3.03534E-01 | -3.18673E-01 | 1.78087E-01 | -3.29838E-02 | -2.23275E-03 | -2.88277E-05 |
| 9 | -4.01015 | -2.01932E-01 | 1.73447E-01 | -1.06638E-01 | 6.27711E-02 | -1.95292E-02 | 1.97795E-03 | -2.08232E-05 |
| 10 | -1.31095 | -1.10407E-01 | 6.81395E-02 | -1.07045E-02 | -5.63625E-03 | 2.9271E-03 | -3.78457E-04 | 0 |
| 11 | -14.3048 | -9.9202E-02 | 4.77363E-02 | -1.80163E-02 | 4.15122E-03 | -5.65664E-04 | 3.46995E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.58 | mm | 0.0143 | printed | TABLE-US-00040 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00040 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.44 | mm | 0.0355 | printed | TABLE-US-00040 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 38.7 | mm | 0.31 | printed | TABLE-US-00040 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.3 | mm | 0.051 | printed | TABLE-US-00040 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.76 | mm | 0.0141 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
