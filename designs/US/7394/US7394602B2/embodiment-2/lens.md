# Miniature camera lens, 3 elements, 2.89 mm, f/2.8

- lens: US7394602B2/embodiment-2
- source: US7394602B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical system for taking
image". It has 3 elements and 6 aspheric surfaces. The focal length is 2.89 mm at f/2.8, with a half
field of 31.7 degrees.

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
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.01836 | 0.602 | 1.543 / 60.3 | element 1, asphere |
| 2 | 3.824 | 0.053 | air | asphere |
| 3 | infinity | 0.528 | air | stop |
| 4 | -0.62407 | 0.35 | 1.632 / 23.4 | element 2, asphere |
| 5 | -0.89356 | 0.07 | air | asphere |
| 6 | 2.02762 | 0.697 | 1.53 / 55.8 | element 3, asphere |
| 7 | 2.59896 | 0.15 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.1 |  |
| 9 | infinity | 0.05 | air |  |
| 10 | infinity | 0.55 | 1.517 / 64.1 |  |
| 11 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.448235 | 3.6567E-02 | 9.28051E-02 | -1.73164E-01 | 0 | 0 |
| 2 | -33.1506 | 5.121E-02 | -6.00915E-01 | 1.02124E+00 | 0 | 0 |
| 4 | -1.12702 | -1.36123E-01 | -2.91997E+00 | 1.79892E+01 | -6.29711E+01 | 6.53559E+01 |
| 5 | -0.181125 | -8.93404E-02 | 5.88791E-01 | 1.64984E-01 | 0 | 0 |
| 6 | -29.0359 | -1.24396E-01 | 1.34962E-01 | -7.5636E-02 | 2.09185E-02 | -2.34988E-03 |
| 7 | -6.90682 | -1.68098E-01 | 6.08137E-02 | -2.3583E-02 | 6.08246E-03 | -1.07127E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.36 | mm | 0.0189 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.56 | mm | 0.0525 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.16 | mm | 0.0973 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
