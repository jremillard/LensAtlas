# Miniature camera lens, 2 elements, 2.52 mm, f/2.8

- lens: US8736986B2/embodiment-9
- source: US8736986B2
- example: Embodiment 9, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.52
- f_number: 2.8
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 2 elements and 4 aspheric surfaces. The focal length is 2.52 mm at f/2.8, with a half field
of 33.6 degrees.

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
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.052 | air | stop |
| 2 | 1.519 | 1.13 | 1.542 / 62.9 | element 1, asphere |
| 3 | -3.813 | 0.208 | air | asphere |
| 4 | infinity | 0.25 | air |  |
| 5 | 5.621 | 0.785 | 1.583 / 30.2 | element 2, asphere |
| 6 | 1.324 | 0.3 | air | asphere |
| 7 | infinity | 0.4 | 1.517 / 64.2 |  |
| 8 | infinity | 0.174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.1073 | -2.4062E-01 | 3.4263E+00 | -2.0961E+01 | 5.3883E+01 | -4.4781E+01 | 0 |
| 3 | 29.693 | -3.3346E-01 | 7.715E-01 | -2.5063E+00 | 3.5133E+00 | -1.1763E+00 | 0 |
| 5 | -21.781 | -7.5129E-01 | -7.5961E-01 | 8.3546E+00 | -4.3666E+01 | 9.751E+01 | -8.9778E+01 |
| 6 | -6.9281 | -2.068E-01 | 1.9378E-01 | -2.026E-01 | 1.3602E-01 | -5.2423E-02 | 8.5947E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.52 | mm | 0.0101 | printed | TABLE-US-00023 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00023 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.19 | mm | 0.0255 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
