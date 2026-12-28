# Miniature camera lens, 4 elements, 1.52 mm, f/2.04

- lens: US9030760B2/embodiment-1
- source: US9030760B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.52
- f_number: 2.04
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.52 mm at f/2.04, with a half field of
40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.184 | 0.288 | 1.544 / 55.9 | element 1, asphere |
| 2 | 10.152 | -0.002 | air | asphere |
| 3 | infinity | 0.157 | air | stop |
| 4 | -11.472 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.565 | 0.078 | air | asphere |
| 6 | 6.425 | 0.557 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.282 | 0.025 | air | asphere |
| 8 | -100 | 0.2 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.312 | 0.4 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.259 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.64773 | -3.2875E-02 | -1.8558E+00 | -4.2115E+00 | 1.4713E+02 | -9.7069E+02 | 1.6649E+03 | 0 |
| 2 | -90 | -7.9906E-01 | -4.4666E+00 | 1.3712E+02 | -2.0723E+03 | 1.2653E+04 | -2.7257E+04 | 0 |
| 4 | -90 | -2.102E+00 | 4.5787E-01 | -6.399E+01 | 4.2035E+02 | -8.8575E+02 | 0 | 0 |
| 5 | -1 | -1.6815E+00 | 8.7304E+00 | -5.6297E+01 | 1.4552E+02 | -1.555E+02 | 0 | 0 |
| 6 | -89.668 | -8.2759E-01 | 1.8574E+01 | -1.527E+02 | 8.0328E+02 | -2.6703E+03 | 4.9597E+03 | -3.94E+03 |
| 7 | -4.3805 | -3.3115E+00 | 3.3155E+01 | -2.1791E+02 | 8.7619E+02 | -1.8855E+03 | 2.0112E+03 | -8.4189E+02 |
| 8 | -90 | 1.3109E+00 | -1.0725E+01 | 3.8645E+01 | -8.0428E+01 | 9.9814E+01 | -6.7518E+01 | 1.8901E+01 |
| 9 | -5.9507 | -2.5903E-01 | -4.5847E-01 | 1.5524E+00 | -1.7359E+00 | 2.4107E-01 | 8.9923E-01 | -4.5315E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.52 | mm | 0.00608 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.44 | mm | 0.0195 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.14 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.51 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.57 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
