# Miniature camera lens, 6 elements, 4.63 mm, f/2.05

- lens: US9588318B2/embodiment-3
- source: US9588318B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 2.05
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and portable device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.63 mm at f/2.05, with a half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.409 | air | stop |
| 2 | 1.749 | 0.65 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.891 | 0.051 | air | asphere |
| 4 | 4.545 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.393 | 0.288 | air | asphere |
| 6 | 6.844 | 0.606 | 1.544 / 55.9 | element 3, asphere |
| 7 | -123.739 | 0.616 | air | asphere |
| 8 | -30.61 | 0.421 | 1.639 / 23.5 | element 4, asphere |
| 9 | 9.845 | 0.042 | air | asphere |
| 10 | 3.632 | 0.415 | 1.639 / 23.5 | element 5, asphere |
| 11 | 4.942 | 0.361 | air | asphere |
| 12 | 2.587 | 0.713 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.743 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.42156 | -5.8099E-03 | -2.6125E-02 | 8.1476E-02 | -1.359E-01 | 1.0381E-01 | -3.143E-02 | 0 |
| 3 | -68.627 | -1.4091E-01 | 3.9669E-01 | -6.3693E-01 | 6.3512E-01 | -3.5624E-01 | 7.9618E-02 | 0 |
| 4 | -27.372 | -2.0931E-01 | 5.4828E-01 | -8.7675E-01 | 9.0644E-01 | -5.312E-01 | 1.2834E-01 | 0 |
| 5 | -19.139 | 5.1235E-02 | 2.5873E-02 | -6.2311E-02 | 1.0984E-01 | -9.0529E-02 | 3.3449E-02 | 0 |
| 6 | -1 | -4.4338E-02 | 6.0516E-02 | -1.8137E-01 | 3.2491E-01 | -3.386E-01 | 1.8701E-01 | -3.9018E-02 |
| 7 | 5 | -2.0157E-02 | -2.7084E-02 | 9.4531E-02 | -2.0009E-01 | 2.1056E-01 | -1.1E-01 | 2.3616E-02 |
| 8 | -10 | -3.9709E-02 | 3.3025E-02 | -1.2893E-02 | -3.9145E-02 | 3.3207E-02 | -9.0943E-03 | 0 |
| 9 | -7.8321 | 6.7092E-03 | -5.3314E-02 | 3.4781E-02 | -1.4608E-02 | 3.2142E-03 | -2.7166E-04 | 0 |
| 10 | -22.872 | 1.2998E-01 | -1.7183E-01 | 9.4694E-02 | -3.2299E-02 | 5.7448E-03 | -3.9277E-04 | 0 |
| 11 | -90 | 7.8341E-02 | -8.3004E-02 | 3.2544E-02 | -7.7587E-03 | 9.8926E-04 | -4.9367E-05 | 0 |
| 12 | -1.7951 | -1.9285E-01 | 4.7426E-02 | -4.3032E-03 | -6.0407E-06 | 2.3004E-05 | -7.2853E-07 | -2.2981E-08 |
| 13 | -2.6545 | -1.2852E-01 | 4.4352E-02 | -1.1993E-02 | 2.1964E-03 | -2.4505E-04 | 1.4931E-05 | -3.7843E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.28 | mm | 0.0662 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.94 | mm | 0.0955 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.61 | mm | 0.0929 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 19.08 | mm | 0.153 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.99 | mm | 0.112 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
