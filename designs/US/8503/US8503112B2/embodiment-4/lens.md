# Miniature camera lens, 4 elements, 4.27 mm, f/2.1

- lens: US8503112B2/embodiment-4
- source: US8503112B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.1
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.27 mm at f/2.1, with a
half field of 37.4 degrees.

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
| 1 | 3.3455 | 0.664 | 1.53 / 55.8 | element 1, asphere |
| 2 | 18.2582 | 0.153 | air | asphere |
| 3 | infinity | 0.762 | air | stop |
| 4 | -32.832 | 0.336 | 1.633 / 23.4 | element 2, asphere |
| 5 | 5.0216 | 0.147 | air | asphere |
| 6 | 73.1241 | 2.8 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.2746 | 0.087 | air | asphere |
| 8 | 1.86114 | 0.665 | 1.633 / 23.4 | element 4, asphere |
| 9 | 0.89411 | 1.3 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.88382E-03 | 2.24706E-03 | -3.67405E-03 | 1.17048E-03 | -5.4389E-04 | 0 | 0 |
| 2 | -1 | -2.3785E-03 | -9.57198E-03 | 1.752E-03 | -2.00168E-03 | 3.6676E-04 | 0 | 0 |
| 4 | -1 | -1.07945E-01 | 3.5176E-02 | -3.29252E-02 | 8.19437E-03 | -3.48922E-03 | 0 | 0 |
| 5 | -1 | -5.66326E-02 | 1.41041E-02 | -4.96038E-03 | 5.0761E-04 | 4.24308E-05 | 0 | 0 |
| 6 | -83 | 3.68427E-02 | -4.47081E-02 | 3.23636E-02 | -1.51021E-02 | 4.24611E-03 | -6.44904E-04 | 4.0568E-05 |
| 7 | -2.82353 | -2.82007E-02 | 1.37607E-03 | 1.25708E-04 | -1.00206E-04 | 1.15157E-05 | 1.85799E-07 | 0 |
| 8 | -4.18499 | -1.20293E-02 | -7.62814E-04 | 3.0765E-04 | -1.87004E-05 | -7.88863E-06 | 1.66461E-06 | -1.01256E-07 |
| 9 | -2.80751 | -1.47932E-02 | 8.95388E-04 | 2.14323E-04 | -9.03545E-05 | 1.36069E-05 | -9.7029E-07 | 2.64401E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.61 | mm | 0.0609 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.86 | mm | 0.0549 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.71 | mm | 0.0297 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
