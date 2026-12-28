# Miniature camera lens, 5 elements, 3.83 mm, f/2

- lens: US8842375B1/embodiment-4
- source: US8842375B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.83 mm at f/2, with a half field of
38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.354 | air | stop |
| 2 | 1.538 | 0.506 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.429 | 0.359 | air | asphere |
| 4 | 2.955 | 0.217 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.964 | 0.194 | air | asphere |
| 6 | -134.429 | 0.519 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.969 | 0.287 | air | asphere |
| 8 | -0.88 | 0.342 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.238 | 0.101 | air | asphere |
| 10 | 1.641 | 0.74 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.469 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.5461 | 1.2682E-01 | -9.2932E-03 | 1.2569E-02 | -3.0793E-02 | 7.0917E-02 | -3.7744E-02 | 0 |
| 3 | -0.29388 | -1.1977E-02 | -2.3613E-02 | 1.3356E-01 | -2.9604E-01 | 3.1715E-01 | -1.5632E-01 | 0 |
| 4 | -30 | -9.9149E-02 | -1.6259E-01 | -2.6947E-02 | 2.4565E-01 | -2.7446E-01 | 7.2818E-02 | 0 |
| 5 | 2.1655 | -2.3433E-01 | 1.0188E-01 | -3.2892E-01 | 5.4603E-01 | -4.6602E-01 | 1.3672E-01 | 0 |
| 6 | -1 | -2.9081E-02 | 1.3121E-02 | 1.2942E-01 | -1.2147E-01 | 3.9195E-02 | -9.8178E-03 | 0 |
| 7 | -5.035 | -1.0571E-01 | -1.452E-01 | 4.2671E-01 | -2.3102E-01 | 3.2912E-02 | 1.0574E-03 | 0 |
| 8 | -3.4298 | -1.4037E-02 | -6.2205E-01 | 1.5221E+00 | -1.3462E+00 | 5.4974E-01 | -8.8302E-02 | 0 |
| 9 | -7.0394 | -3.584E-01 | 3.1803E-01 | -1.4434E-01 | 8.627E-02 | -3.6101E-02 | 5.3758E-03 | 0 |
| 10 | -3.2175 | -4.0521E-01 | 2.7583E-01 | -1.5072E-01 | 5.3033E-02 | -9.0915E-03 | 4.9631E-04 | 1.5614E-05 |
| 11 | -0.61528 | -2.7123E-01 | 1.1586E-01 | -4.3232E-02 | 1.0625E-02 | -1.6835E-03 | 1.5564E-04 | -7.0308E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.68 | mm | 0.0374 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.86 | mm | 0.0789 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.49 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 52.57 | mm | 0.421 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
