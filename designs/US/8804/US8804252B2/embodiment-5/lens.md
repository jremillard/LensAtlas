# Miniature camera lens, 4 elements, 1.52 mm, f/1.65

- lens: US8804252B2/embodiment-5
- source: US8804252B2
- example: Embodiment 5, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.52
- f_number: 1.65
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.52 mm at f/1.65, with a
half field of 18 degrees.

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
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.174 | air | stop |
| 2 | 0.68472 | 0.428 | 1.535 / 56.3 | element 1, asphere |
| 3 | 7.5758 | 0.045 | air | asphere |
| 4 | 1.43279 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 0.59599 | 0.134 | air | asphere |
| 6 | -6.8459 | 0.297 | 1.535 / 56.3 | element 3, asphere |
| 7 | -0.7745 | 0.03 | air | asphere |
| 8 | 1.04738 | 0.251 | 1.535 / 56.3 | element 4, asphere |
| 9 | 0.61071 | 0.2 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.74394 | 7.67855E-01 | 2.85173E-01 | 1.08695E+00 | 9.14077E+00 | 0 | 0 | 0 |
| 3 | -31.0234 | -6.12879E-01 | -2.42817E+00 | 5.31112E+01 | -1.97787E+02 | 0 | 0 | 0 |
| 4 | -43.07 | -8.70935E-01 | -2.50827E+01 | 2.38105E+02 | -1.00108E+03 | 1.42907E+03 | 0 | 0 |
| 5 | 0.197778 | -2.07636E+00 | -1.74091E+01 | 8.77537E+01 | -4.2479E+02 | 1.05604E+03 | 0 | 0 |
| 6 | 1 | 2.11505E+00 | -1.76472E+01 | 5.52577E+01 | -6.10107E+02 | 2.76E+03 | 5.26496E+03 | -4.12744E+04 |
| 7 | -1.53228 | -8.49836E-01 | 2.569E+01 | -1.8106E+02 | 3.65699E+02 | 3.04864E+03 | -5.56619E+03 | -2.4154E+04 |
| 8 | -35.7506 | -1.39141E+00 | -2.91471E-01 | 2.73154E+00 | 2.52257E+02 | -1.82728E+03 | 7.65952E+03 | -1.61253E+04 |
| 9 | -0.185267 | -4.47183E+00 | 1.11808E+01 | -1.97633E+01 | -3.54937E+01 | 1.81577E+02 | -3.90419E+01 | -6.37895E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.52 | mm | 0.00608 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.77 | mm | 0.0142 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.61 | mm | 0.0129 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.43 | mm | 0.0274 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
