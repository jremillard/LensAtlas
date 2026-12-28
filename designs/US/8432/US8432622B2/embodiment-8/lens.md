# Wide-angle lens, 4 elements, 2.15 mm, f/2.2

- lens: US8432622B2/embodiment-8
- source: US8432622B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.15
- f_number: 2.2
- half_field_deg: 45.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.15 mm at f/2.2, with a half field of
45.4 degrees.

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
- Half field: 45.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.3946 | 1.192 | 1.53 / 55.8 | element 1, asphere |
| 2 | 4.2581 | 2.251 | air | asphere |
| 3 | infinity | 0.219 | air | stop |
| 4 | -11.4447 | 2 | 1.53 / 55.8 | element 2, asphere |
| 5 | -0.83717 | 0.364 | air | asphere |
| 6 | -5.324 | 0.5 | 1.634 / 23.8 | element 3, asphere |
| 7 | 1.14208 | 0.283 | air | asphere |
| 8 | 5.3393 | 2.042 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.57116 | 1 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.2 |  |
| 11 | infinity | 0.644 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -20 | 1.13542E-02 | -6.61062E-04 | 1.78965E-05 | -2.96797E-07 |
| 2 | 3 | 9.95189E-03 | 2.94697E-03 | -3.46254E-04 | -1.86235E-04 |
| 4 | 3 | -8.92555E-02 | 6.02578E-02 | -2.59106E-01 | 1.70551E-01 |
| 5 | -2.50112 | -8.17578E-02 | 8.1979E-03 | -2.47377E-03 | -1.91276E-03 |
| 6 | -20 | -3.22492E-02 | 5.56022E-04 | 2.01451E-03 | -1.54148E-04 |
| 7 | -6.4351 | -1.15179E-02 | 3.95529E-03 | -9.20852E-04 | 3.51251E-05 |
| 8 | 1.39354 | 9.54218E-03 | -2.34703E-03 | 2.02828E-04 | 1.50457E-05 |
| 9 | -1.02822 | 2.77301E-02 | -6.30725E-03 | 1.32246E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.15 | mm | 0.0086 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.83 | mm | 0.0546 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.44 | mm | 0.0115 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
