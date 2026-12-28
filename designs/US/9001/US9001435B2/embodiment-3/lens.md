# Miniature camera lens, 5 elements, 3.82 mm, f/2.05

- lens: US9001435B2/embodiment-3
- source: US9001435B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.05
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm at f/2.05, with a
half field of 36.2 degrees.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.333 | air | stop |
| 2 | 1.453 | 0.615 | 1.575 / 56.5 | element 1, asphere |
| 3 | -37.411 | 0.045 | air | asphere |
| 4 | -147.723 | 0.22 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.173 | 0.471 | air | asphere |
| 6 | -5.997 | 0.342 | 1.607 / 26.6 | element 3, asphere |
| 7 | -7.276 | 0.445 | air | asphere |
| 8 | -1405.752 | 0.333 | 1.634 / 23.8 | element 4, asphere |
| 9 | 22.835 | 0.1 | air | asphere |
| 10 | 2.1 | 0.986 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.631 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.231 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.21698 | -2.6574E-02 | 1.3005E-01 | -3.702E-01 | 5.4238E-01 | -3.9345E-01 | 1.0125E-01 | 0 |
| 3 | -1 | 4.3508E-02 | -2.6842E-01 | 1.1627E+00 | -2.2726E+00 | 2.0129E+00 | -6.5508E-01 | 0 |
| 4 | 5 | -1.1632E-02 | -6.1288E-02 | 7.5249E-01 | -1.8497E+00 | 1.8864E+00 | -6.5142E-01 | 0 |
| 5 | -7.9533 | -6.1256E-03 | 1.0753E-01 | -9.4766E-02 | 6.2074E-02 | -1.3675E-01 | 2.7117E-01 | 0 |
| 6 | -29.328 | -1.7811E-01 | -2.8881E-01 | -1.3079E-01 | 3.1629E+00 | -8.7112E+00 | 1.0096E+01 | -4.1663E+00 |
| 7 | -21.689 | -1.2314E-01 | -6.5455E-02 | -8.4805E-01 | 3.0613E+00 | -4.5319E+00 | 3.2924E+00 | -9.1625E-01 |
| 8 | -0.99903 | 4.0718E-01 | -8.0784E-01 | 8.4035E-01 | -6.2637E-01 | 2.6984E-01 | -5.4462E-02 | 3.4251E-03 |
| 9 | -11.416 | 1.84E-01 | -2.4507E-01 | 1.3447E-01 | -5.9169E-02 | 2.0717E-02 | -4.144E-03 | 3.2581E-04 |
| 10 | -1.9475 | -3.7821E-01 | 2.5533E-01 | -1.015E-01 | 2.6053E-02 | -4.1773E-03 | 3.7687E-04 | -1.4543E-05 |
| 11 | -3.7621 | -1.8405E-01 | 1.1055E-01 | -5.4529E-02 | 1.7585E-02 | -3.3631E-03 | 3.4204E-04 | -1.4157E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.9 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -62.45 | mm | 0.5 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -35.44 | mm | 0.284 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -51.58 | mm | 0.413 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
