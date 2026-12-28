# Miniature camera lens, 4 elements, 1.47 mm, f/1.65

- lens: US8804252B2/embodiment-4
- source: US8804252B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.47
- f_number: 1.65
- half_field_deg: 18.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.47 mm at f/1.65, with a
half field of 18.6 degrees.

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
- Half field: 18.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.74197 | 0.457 | 1.544 / 55.9 | element 1, asphere |
| 2 | -5.1968 | 0.009 | air | asphere |
| 3 | infinity | 0.033 | air | stop |
| 4 | 1.75963 | 0.2 | 1.633 / 23.4 | element 2, asphere |
| 5 | 0.53643 | 0.124 | air | asphere |
| 6 | 10.7527 | 0.299 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.73842 | 0.03 | air | asphere |
| 8 | 1.43744 | 0.25 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.70286 | 0.2 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.03417 | 6.83587E-01 | 2.04679E-01 | -2.35422E-01 | 7.4281E+00 | 0 | 0 | 0 |
| 2 | -55.912 | 4.09601E-02 | -2.76382E+00 | 4.13961E+01 | -1.40488E+02 | 0 | 0 | 0 |
| 4 | -90 | -5.65197E-01 | -2.4185E+01 | 2.38185E+02 | -9.7321E+02 | 1.09552E+03 | 0 | 0 |
| 5 | -0.505815 | -3.15885E+00 | -1.06163E+01 | 3.25438E+01 | -3.26891E+02 | 9.16636E+02 | 0 | 0 |
| 6 | 1 | 1.04667E+00 | -1.86089E+01 | 1.15664E+01 | -4.53109E+02 | 2.76E+03 | 5.28496E+03 | -4.12744E+04 |
| 7 | -1.18968 | -1.05557E+00 | 2.32261E+01 | -1.87777E+02 | 5.4736E+02 | 3.09133E+03 | -5.56619E+03 | -2.4154E+04 |
| 8 | -87.5233 | -1.69576E+00 | -2.14394E+00 | 2.26124E+01 | 2.80324E+02 | -2.0264E+03 | 6.87203E+03 | -1.367E+04 |
| 9 | -2.82274 | -3.07577E+00 | 8.67727E+00 | -8.52278E+00 | -6.81229E+01 | 2.08063E+02 | 2.12785E+02 | -1.23214E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.47 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.23 | mm | 0.00984 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.28 | mm | 0.0102 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.87 | mm | 0.023 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
