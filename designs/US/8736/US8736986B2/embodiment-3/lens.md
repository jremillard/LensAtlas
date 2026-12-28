# Miniature camera lens, 2 elements, 2.66 mm, f/2.8

- lens: US8736986B2/embodiment-3
- source: US8736986B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.66
- f_number: 2.8
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 2 elements and 4 aspheric surfaces. The focal length is 2.66 mm at f/2.8, with a half field
of 32.6 degrees.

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
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.073 | air | stop |
| 2 | 1.344 | 1.04 | 1.544 / 55.9 | element 1, asphere |
| 3 | -10.862 | 0.514 | air | asphere |
| 4 | 28.71 | 0.933 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.032 | 0.2 | air | asphere |
| 6 | infinity | 0.4 | 1.517 / 64.2 |  |
| 7 | infinity | 0.229 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.1866 | -2.1322E-01 | 3.4377E+00 | -2.0173E+01 | 5.1391E+01 | -4.4781E+01 | 0 |
| 3 | -30 | -3.2361E-01 | 6.9639E-01 | -2.5046E+00 | 2.9469E+00 | -1.5102E+00 | 0 |
| 4 | 30 | -5.7823E-01 | -8.7973E-01 | 8.934E+00 | -4.4576E+01 | 9.7113E+01 | -8.8882E+01 |
| 5 | -5.9694 | -2.3683E-01 | 2.1074E-01 | -2.1459E-01 | 1.3497E-01 | -5.2349E-02 | 9.2034E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.66 | mm | 0.0106 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00006 or the text next to it |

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
