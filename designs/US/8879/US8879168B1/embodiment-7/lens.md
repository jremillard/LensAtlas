# Miniature camera lens, 4 elements, 1.21 mm, f/2.25

- lens: US8879168B1/embodiment-7
- source: US8879168B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.21
- f_number: 2.25
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.21 mm at f/2.25, with a half field of 39.4 degrees.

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
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.002 | air | stop |
| 2 | 1.964 | 0.379 | 1.542 / 62.9 | element 1, asphere |
| 3 | -0.764 | 0.071 | air | asphere |
| 4 | -1.605 | 0.18 | 1.633 / 23.4 | element 2, asphere |
| 5 | -20.135 | 0.098 | air | asphere |
| 6 | -0.6 | 0.4 | 1.514 / 56.8 | element 3, asphere |
| 7 | -0.372 | 0.05 | air | asphere |
| 8 | 0.786 | 0.24 | 1.633 / 23.4 | element 4, asphere |
| 9 | 0.392 | 0.3 | air | asphere |
| 10 | infinity | 0.145 | 1.517 / 64.2 |  |
| 11 | infinity | 0.183 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.034 | -7.2843E-01 | -2.9183E+00 | -4.9097E+00 | -4.0115E+02 | 0 | 0 | 0 |
| 3 | -22.871 | -7.4869E+00 | 4.8449E+01 | -2.5211E+02 | 4.6588E+02 | 0 | 0 | 0 |
| 4 | -27.875 | -4.1759E+00 | -1.3019E+01 | 3.1822E+02 | -2.5505E+03 | 7.2078E+03 | 6.265E-07 | 0 |
| 5 | -49.19 | -1.9226E+00 | 9.6663E+00 | -5.4791E+01 | 1.0263E+02 | 0 | 0 | 0 |
| 6 | -2.008 | -1.3068E+00 | 2.8009E+01 | -1.6558E+02 | 6.2555E+02 | -1.3654E+03 | 1.5131E+03 | -6.577E+02 |
| 7 | -1.4562 | -8.2708E-01 | 1.0785E+01 | -8.0473E+01 | 3.5698E+02 | -6.2098E+02 | 3.5265E+02 | 0 |
| 8 | -18.86 | 6.9571E-01 | -1.2704E+01 | 6.0118E+01 | -1.54E+02 | 2.0335E+02 | -1.2947E+02 | 3.1304E+01 |
| 9 | -3.5665 | -1.3961E+00 | 3.3601E+00 | -5.0612E+00 | 3.351E+00 | -4.1787E-01 | -3.7943E-01 | 9.0462E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.21 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.07 | mm | 0.00856 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.77 | mm | 0.0222 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.61 | mm | 0.0129 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
