# Miniature camera lens, 5 elements, 3.85 mm, f/2.72

- lens: US8786962B2/embodiment-6
- source: US8786962B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 2.72
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing system". It has
5 elements and 10 aspheric surfaces. The focal length is 3.85 mm at f/2.72, with a half field of
36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.155 | air | stop |
| 2 | 1.53691 | 0.602 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.0124 | 0.098 | air | asphere |
| 4 | -4.849 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | -93.4579 | 0.258 | air | asphere |
| 6 | 8.0942 | 0.283 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.7561 | 0.433 | air | asphere |
| 8 | -0.84009 | 0.28 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.03817 | 0.187 | air | asphere |
| 10 | 2.77117 | 1.011 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.60962 | 0.6 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.441 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.192293 | -6.35001E-03 | 2.18335E-02 | -1.22634E-01 | 1.96544E-01 | -1.68771E-01 | 5.32871E-03 | 0 |
| 3 | 20 | -1.47648E-01 | 2.61083E-02 | -5.77285E-02 | 7.63358E-02 | 4.02608E-02 | -8.43956E-03 | 0 |
| 4 | -73.4947 | -2.70171E-01 | 3.9135E-01 | -3.14101E-01 | 2.30682E-01 | -1.28767E-03 | -6.15793E-02 | 0 |
| 5 | 20 | -1.66946E-01 | 3.37259E-01 | -2.33866E-01 | 1.67676E-02 | -1.74359E-03 | 4.72999E-03 | 0 |
| 6 | -41.9497 | -1.85E-01 | -1.294E-01 | 1.88037E-01 | 4.52168E-03 | -2.28478E-01 | 3.05477E-01 | -1.549E-01 |
| 7 | 10.5642 | -6.20851E-02 | -1.61939E-01 | 1.2191E-01 | 8.61444E-02 | -2.08141E-02 | -5.4484E-03 | 0 |
| 8 | -2.50052 | 1.03726E-01 | -4.1904E-01 | 4.53469E-01 | -1.71137E-01 | -2.17403E-02 | 6.84839E-04 | -3.3503E-03 |
| 9 | -0.670785 | 1.9708E-01 | -1.24276E-01 | 4.41607E-02 | 5.56099E-02 | -2.47016E-02 | -2.72078E-02 | 1.58864E-02 |
| 10 | -35.3868 | -1.46016E-01 | 4.54654E-02 | -1.56447E-02 | 2.74964E-03 | 8.66152E-04 | -5.56226E-05 | -5.24432E-05 |
| 11 | -9.21211 | -5.82103E-02 | 1.93389E-02 | -6.54035E-03 | 1.34373E-03 | -1.53336E-04 | 7.16877E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.17 | mm | 0.0254 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.88 | mm | 0.063 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.23 | mm | 0.0498 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.35 | mm | 0.123 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.18 | mm | 0.0814 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
