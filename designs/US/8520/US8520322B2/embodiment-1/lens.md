# Camera lens, 5 elements, 17.15 mm, f/5

- lens: US8520322B2/embodiment-1
- source: US8520322B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.15
- f_number: 5
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Largan Precision Co., Ltd. from the patent "Lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 17.15 mm at f/5, with a half field of 38.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1436 | 2.6 | 1.583 / 30.2 | element 1, asphere |
| 2 | 5.3332 | 1.102 | air | asphere |
| 3 | 37.3795 | 0.787 | 1.514 / 56.8 | element 2, asphere |
| 4 | -99.9985 | 0.378 | air | asphere |
| 5 | infinity | 0.199 | air | stop |
| 6 | 35.903 | 3.073 | 1.772 / 49.6 | element 3 |
| 7 | -4.496 | 0.01 | air |  |
| 8 | -4.496 | 2.272 | 1.847 / 23.8 | element 4 |
| 9 | -7.503 | 3.164 | air |  |
| 10 | -4.946 | 0.9 | 1.487 / 70.4 | element 5 |
| 11 | -38.642 | 4 | air |  |
| 12 | infinity | 0.7 | 1.516 / 64.1 |  |
| 13 | infinity | 3.619 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.0867676 | 3.14455E-05 | 5.02475E-06 | -1.26917E-07 | 0 |
| 2 | 1.59858 | 2.00518E-04 | 9.33922E-05 | -9.98597E-06 | 2.07407E-06 |
| 3 | -26.849 | -2.64671E-03 | -1.43816E-04 | 1.46857E-06 | -2.94437E-06 |
| 4 | -11.1994 | -3.85852E-03 | -1.90894E-04 | -1.32703E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.15 | mm | 0.0686 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -76.61 | mm | 0.613 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 53.08 | mm | 0.425 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.35 | mm | 0.0428 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.27 | mm | 0.162 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.74 | mm | 0.0939 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
