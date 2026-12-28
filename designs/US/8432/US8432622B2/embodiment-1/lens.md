# Wide-angle lens, 4 elements, 1.55 mm, f/2

- lens: US8432622B2/embodiment-1
- source: US8432622B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.55
- f_number: 2
- half_field_deg: 54
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.55 mm at f/2, with a half field of 54
degrees.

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
- Half field: 54.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.0762 | 0.759 | 1.514 / 56.8 | element 1, asphere |
| 2 | 2.10392 | 5.963 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | -10 | 1.964 | 1.543 / 56.5 | element 2, asphere |
| 5 | -0.93212 | 0.356 | air | asphere |
| 6 | -2.36863 | 0.5 | 1.65 / 21.4 | element 3, asphere |
| 7 | 2 | 0.25 | air | asphere |
| 8 | 4.3224 | 1.8 | 1.543 / 56.5 | element 4, asphere |
| 9 | -1.74118 | 1.3 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.742 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.352591 | -2.25021E-04 | -8.54015E-05 | 3.45667E-06 | -5.60312E-08 | 0 |
| 2 | -0.674486 | 5.19502E-03 | -9.91951E-04 | 9.05206E-05 | -8.42389E-06 | 0 |
| 4 | 3 | -1.1071E-01 | 2.27026E-01 | -5.1827E-01 | 3.58628E-01 | 0 |
| 5 | -2.7683 | -8.17732E-02 | 3.11266E-02 | -1.8095E-02 | 4.3271E-03 | 0 |
| 6 | -20 | -2.96268E-02 | 3.42145E-03 | 4.23359E-03 | -7.45529E-04 | 0 |
| 7 | -9.15329 | -9.87215E-03 | 2.22056E-03 | -5.69019E-04 | 4.17867E-05 | 0 |
| 8 | -2.17998 | -1.88236E-03 | 1.63832E-04 | 1.04585E-04 | 1.2668E-05 | -1.64704E-06 |
| 9 | -1.03946 | 1.50242E-02 | -1.92394E-03 | 6.5584E-04 | 1.49573E-05 | 5.08835E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.55 | mm | 0.0062 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.7 | mm | 0.0536 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.76 | mm | 0.0141 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
