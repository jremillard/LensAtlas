# Miniature camera lens, 3 elements, 1.7 mm, f/2.45

- lens: US8724235B2/embodiment-3
- source: US8724235B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7
- f_number: 2.45
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Photographing lens system". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.7 mm at f/2.45, with a half field of
37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.45559 | 0.414 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.46672 | -0.038 | air | asphere |
| 3 | infinity | 0.352 | air | stop |
| 4 | -0.36549 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.46465 | 0.058 | air | asphere |
| 6 | 1.68832 | 0.519 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.23956 | 0.3 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.271 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -41.8865 | 9.43122E-01 | -9.6501E+00 | 3.14117E+01 | -7.45039E+01 | 0 |
| 2 | 0 | -9.48167E-01 | 1.13202E+00 | -1.13477E+01 | 4.20205E+01 | 0 |
| 4 | -2.00315 | -1.39775E+00 | 1.39985E+01 | 1.5048E+01 | -1.57359E+02 | 0 |
| 5 | -2.13661 | -6.05446E-01 | 6.49971E+00 | 9.11346E+00 | -3.77079E+01 | 0 |
| 6 | -25.7014 | -4.38448E-03 | -7.67919E-02 | 4.78071E-03 | 0 | 0 |
| 7 | -20.2952 | -3.25462E-01 | 5.37882E-01 | -6.92228E-01 | 4.27423E-01 | -1.19507E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.7 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -124.08 | mm | 0.993 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.47 | mm | 0.116 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
