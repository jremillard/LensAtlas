# Miniature camera lens, 5 elements, 2.95 mm, f/2.48

- lens: US8780459B2/embodiment-4
- source: US8780459B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 2.48
- half_field_deg: 43.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical imaging lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.95 mm at f/2.48, with a half field
of 43.3 degrees.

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
- Half field: 43.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.72 | 0.395 | 1.544 / 55.9 | element 1, asphere |
| 2 | -9.384 | -0.005 | air | asphere |
| 3 | infinity | 0.123 | air | stop |
| 4 | -2.275 | 0.283 | 1.64 / 23.3 | element 2, asphere |
| 5 | -2.022 | 0.341 | air | asphere |
| 6 | -1.499 | 0.26 | 1.64 / 23.3 | element 3, asphere |
| 7 | 37.968 | 0.078 | air | asphere |
| 8 | -13.837 | 1.012 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.644 | 0.181 | air | asphere |
| 10 | -30.307 | 0.405 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.803 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -11.835 | 1.8411E-01 | -2.3323E-01 | -6.0666E-01 | 5.2851E-01 | -2.9374E-01 | 1.855E-01 |
| 2 | -35.721 | -1.1054E-01 | -3.8636E-01 | 6.6428E-01 | -3.4499E-01 | -1.0304E+00 | 1.4215E+00 |
| 4 | -10.803 | 3.9606E-02 | -2.9265E-01 | 1.6517E+00 | -1.7164E+00 | 1.242E+00 | -7.4013E-01 |
| 5 | -3.2337 | 7.0923E-02 | 8.1319E-03 | -1.8491E-01 | 8.8612E-01 | 3.6308E-01 | -4.692E-01 |
| 6 | -2.3902 | -3.6849E-01 | -5.6447E-01 | 4.9326E-01 | 6.4244E-01 | 3.3098E-01 | 0 |
| 7 | 1 | -1.5114E-01 | -1.1678E-01 | 1.6374E-01 | -2.4468E-02 | 1.1698E-02 | 0 |
| 8 | -50 | -2.2401E-02 | 8.1115E-02 | -2.4457E-01 | 2.9785E-01 | -1.6012E-01 | 3.3058E-02 |
| 9 | -3.0017 | -2.6624E-01 | 2.231E-01 | -1.3868E-01 | 7.3858E-02 | -1.4052E-02 | -3.8509E-04 |
| 10 | -1.1021 | -2.4816E-02 | -2.7843E-02 | 1.193E-02 | -8.2825E-04 | -1.5504E-04 | 1.7515E-05 |
| 11 | -6.6324 | -5.7947E-02 | 1.4158E-02 | -5.463E-03 | 1.551E-03 | -2.3963E-04 | 1.4898E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 19.81 | mm | 0.158 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.25 | mm | 0.018 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.21 | mm | 0.00968 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.47 | mm | 0.0118 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
