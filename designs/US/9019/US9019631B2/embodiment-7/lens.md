# Miniature camera lens, 2 elements, 3.03 mm, f/2.8

- lens: US9019631B2/embodiment-7
- source: US9019631B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.03
- f_number: 2.8
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It
has 2 elements and 4 aspheric surfaces. The focal length is 3.03 mm at f/2.8, with a half field of
29.5 degrees.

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
- Half field: 29.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.105 | air | stop |
| 2 | 1.128 | 0.545 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.585 | 0.589 | air | asphere |
| 4 | -5.184 | 1.307 | 1.64 / 23.3 | element 2, asphere |
| 5 | 17.766 | 0.3 | air | asphere |
| 6 | infinity | 0.3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.468 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.7498 | -3.3271E-02 | 5.447E-01 | -4.112E+00 | 1.1673E+01 | -1.4677E+01 | 0 |
| 3 | -1 | -1.6447E-01 | -1.729E-01 | -6.4497E-01 | -2.0187E-01 | -5.3695E-01 | 0 |
| 4 | 8.9102 | -4.6116E-01 | 1.4407E+00 | -1.3298E+01 | 4.2624E+01 | -6.0932E+01 | 0 |
| 5 | -100 | -4.4469E-02 | -9.7257E-03 | -1.0913E-02 | 1.2951E-02 | -9.2948E-03 | 2.4667E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.42 | mm | 0.0194 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.14 | mm | 0.0491 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
