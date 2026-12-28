# Wide-angle lens, 5 elements, 1.37 mm, f/2.4

- lens: US8743480B2/embodiment-2
- source: US8743480B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.37
- f_number: 2.4
- half_field_deg: 47.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 1.37 mm at f/2.4, with a
half field of 47.8 degrees.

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
- Half field: 47.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.814 | 0.402 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.199 | 0.174 | air | asphere |
| 3 | -2.494 | 0.354 | 1.544 / 55.9 | element 2, asphere |
| 4 | -2.89 | -0.008 | air | asphere |
| 5 | infinity | 0.074 | air | stop |
| 6 | -38.715 | 0.626 | 1.535 / 56.3 | element 3, asphere |
| 7 | -0.553 | 0.233 | air | asphere |
| 8 | -0.279 | 0.206 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.775 | 0.072 | air | asphere |
| 10 | 0.459 | 0.406 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.995 | 0.4 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -19.993 | 1.2251E-01 | -6.0422E-02 | -3.7085E-03 | 4.6146E-02 | -2.7574E-02 | 6.4816E-03 | 0 |
| 2 | -15.423 | 2.1088E-01 | -4.321E-01 | 8.455E-01 | -1.0589E+00 | 8.0556E-01 | -2.428E-01 | 0 |
| 3 | -7.64 | 7.3291E-01 | -8.5315E+00 | 4.9375E+01 | -1.5335E+02 | 1.8703E+02 | 1.8078E-06 | 0 |
| 4 | -20 | -9.7557E-01 | 3.5653E+00 | -4.7098E+01 | 2.1923E+02 | 1.9727E+02 | -1.8065E-08 | 0 |
| 6 | -1 | -1.52E+00 | 3.8401E+00 | -1.2602E+02 | 9.8045E+02 | -3.3211E+03 | 5.7411E+03 | 0 |
| 7 | -7.2804 | -4.3029E+00 | 1.9927E+01 | -7.5031E+01 | 1.4358E+02 | -1.143E+02 | -8.3588E+00 | 0 |
| 8 | -3.1047 | -4.447E+00 | 3.8595E+01 | -1.6027E+02 | 3.6889E+02 | -4.2661E+02 | 1.6291E+02 | 1.6291E-01 |
| 9 | -0.47538 | -1.2734E+00 | 1.4567E+01 | -4.5553E+01 | 8.0284E+01 | -7.721E+01 | 3.1055E+01 | 1.0333E-01 |
| 10 | -6.3024 | 1.7484E-02 | -9.3319E-01 | 2.241E+00 | -3.1247E+00 | 2.461E+00 | -9.9628E-01 | 0 |
| 11 | -0.62583 | -3.9906E-01 | -5.2273E-01 | 1.7233E+00 | -2.3485E+00 | 1.7007E+00 | -6.5048E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.37 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.28 | mm | 0.0422 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -48.85 | mm | 0.391 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.04 | mm | 0.00832 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.81 | mm | 0.00648 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.26 | mm | 0.0101 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
