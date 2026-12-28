# Miniature camera lens, 6 elements, 3.56 mm, f/2.4

- lens: US8743483B2/embodiment-9
- source: US8743483B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.4
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.56 mm at f/2.4, with a half field of
38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.134 | air | stop |
| 2 | 1.56 | 0.23 | 1.634 / 23.8 | element 1, asphere |
| 3 | 1.2 | 0.1 | air | asphere |
| 4 | 1.465 | 0.599 | 1.544 / 55.9 | element 2, asphere |
| 5 | -22.101 | 0.29 | air | asphere |
| 6 | -3.796 | 0.519 | 1.543 / 56.5 | element 3, asphere |
| 7 | -3.828 | 0.24 | air | asphere |
| 8 | 4.719 | 0.313 | 1.65 / 21.4 | element 4, asphere |
| 9 | 2.556 | 0.34 | air | asphere |
| 10 | 3.803 | 0.449 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.27 | 0.05 | air | asphere |
| 12 | 1.445 | 0.32 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.707 | 0.5 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.519 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.2614 | -4.1748E-02 | 3.5481E-03 | -2.0047E-02 | -5.6703E-02 | 7.044E-02 | -2.9895E-02 |
| 3 | -1.0972 | -1.383E-01 | 1.712E-02 | 4.0577E-02 | -1.6886E-01 | 1.5849E-01 | -3.7779E-02 |
| 4 | -1.8835 | -3.1404E-02 | 2.8344E-02 | -8.5333E-02 | 9.6217E-02 | -1.5296E-02 | 0 |
| 5 | 40 | -1.107E-01 | 2.0014E-02 | -1.6721E-01 | 3.1016E-01 | -1.0243E-01 | 0 |
| 6 | 3.9239 | -1.2993E-01 | -4.6181E-02 | -8.5426E-02 | 6.8963E-01 | -5.87E-01 | 1.4157E-01 |
| 7 | -85.628 | -1.2997E-01 | -1.4666E-01 | 2.63E-01 | -6.8447E-02 | -2.2715E-03 | -2.4207E-03 |
| 8 | -5.3575 | -1.3104E-02 | -2.1791E-01 | 1.4591E-01 | -4.8719E-02 | 1.9492E-02 | -1.0195E-02 |
| 9 | -20 | 9.2254E-03 | -1.2072E-01 | 7.4135E-02 | -1.7989E-02 | 1.6787E-03 | 5.6513E-05 |
| 10 | -31.529 | 1.518E-01 | -2.3249E-01 | 1.0531E-01 | -2.3569E-02 | 2.2296E-03 | 0 |
| 11 | -0.070211 | 4.6027E-01 | -5.4271E-01 | 3.0182E-01 | -8.5269E-02 | 1.1326E-02 | -5.224E-04 |
| 12 | -11.709 | -1.331E-01 | -5.2904E-02 | 8.7809E-02 | -3.4075E-02 | 5.5371E-03 | -3.2947E-04 |
| 13 | -4.2553 | -1.7829E-01 | 9.7661E-02 | -3.1896E-02 | 5.7743E-03 | -5.2194E-04 | 1.6949E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.89 | mm | 0.0871 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 177.56 | mm | 1.42 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.1 | mm | 0.0728 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
