# Miniature camera lens, 2 elements, 2.87 mm, f/3

- lens: US8736986B2/embodiment-6
- source: US8736986B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 3
- half_field_deg: 27.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 2 elements and 4 aspheric surfaces. The focal length is 2.87 mm at f/3, with a half field of
27.1 degrees.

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
- Half field: 27.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.675 | 0.499 | 1.592 / 68.4 | element 1, asphere |
| 2 | -100 | 0.1 | air | asphere |
| 3 | infinity | 0.645 | air | stop |
| 4 | 9.398 | 1.056 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.433 | 0.45 | air | asphere |
| 6 | infinity | 0.2 | 1.517 / 64.2 |  |
| 7 | infinity | 0.457 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.8536 | -2.9274E-02 | -2.1279E-01 | -4.299E-01 | 6.2622E-01 | -1.5695E+00 | 2.0042E+00 | 0 |
| 2 | 50 | -2.8652E-01 | -2.3473E-01 | -6.2913E-01 | 3.77E+00 | -2.9803E+00 | -1.2483E-05 | 0 |
| 4 | -49.133 | -2.7943E-01 | -8.1656E-02 | -1.1884E+00 | 3.103E+00 | -4.4078E+00 | -4.351E+00 | 2.2486E-04 |
| 5 | -0.29209 | -5.4008E-02 | -1.0497E-01 | 8.6979E-02 | -5.4904E-02 | 1.5792E-02 | -2.6208E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 279 | mm | 2.23 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.42 | mm | 0.115 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element1` (calculated 2.78787). The patent means something else, or the number was misread.
