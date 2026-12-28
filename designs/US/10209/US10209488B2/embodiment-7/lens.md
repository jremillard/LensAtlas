# Wide-angle lens, 5 elements, 1.59 mm, f/2.43

- lens: US10209488B2/embodiment-7
- source: US10209488B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.59
- f_number: 2.43
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.59 mm at f/2.43, with a half field of 59.9 degrees.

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
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.642 | 0.37 | 1.545 / 56.1 | element 1, asphere |
| 2 | -281.253 | 0.505 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 5.775 | 0.785 | 1.545 / 56.1 | element 2, asphere |
| 5 | -1.058 | -0.127 | air | asphere |
| 6 | infinity | 0.157 | air |  |
| 7 | 2.33 | 0.22 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.365 | 0.255 | air | asphere |
| 9 | -4.55 | 0.808 | 1.545 / 56.1 | element 4, asphere |
| 10 | -0.785 | 0.038 | air | asphere |
| 11 | 0.962 | 0.3 | 1.66 / 20.4 | element 5, asphere |
| 12 | 0.498 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -51.651 | 2.8843E-01 | -2.0867E-01 | 1.1314E-01 | -1.0828E-02 | -1.3513E-02 | 3.8124E-03 | 0 |
| 2 | -90 | 8.3652E-01 | -1.1983E+00 | 2.3176E+00 | -2.9081E+00 | 3.588E+00 | -1.9987E+00 | 0 |
| 4 | -12.861 | -9.6076E-02 | -7.0407E-01 | 6.8855E+00 | -5.7383E+01 | 1.5954E+02 | 0 | 0 |
| 5 | -0.06351 | -4.3514E-01 | 1.872E+00 | -3.8318E+00 | 8.8638E-01 | 1.9816E+00 | 0 | 0 |
| 7 | -46.374 | -4.2809E-01 | 6.6269E-01 | 3.5256E-01 | -2.8454E+00 | 2.6384E+00 | -4.7533E-01 | 0 |
| 8 | -1.902 | -3.6688E-01 | 2.4695E-02 | 1.3952E+00 | -2.6981E+00 | 2.0608E+00 | -5.7203E-01 | 0 |
| 9 | 0.99168 | 4.3948E-01 | -4.87E-01 | -4.3163E-01 | 1.8722E+00 | -2.1664E+00 | 1.1322E+00 | -2.2794E-01 |
| 10 | -4.7713 | -1.4812E-01 | 4.6497E-01 | -7.6835E-01 | 6.7954E-01 | -3.1902E-01 | 8.037E-02 | -9.4343E-03 |
| 11 | -4.8346 | -2.0975E-01 | -1.0201E-01 | 2.2687E-01 | -3.0376E-01 | 2.2089E-01 | -7.3003E-02 | 8.8321E-03 |
| 12 | -3.2683 | -2.2278E-01 | 1.2159E-01 | -5.3872E-02 | 1.666E-02 | -3.7742E-03 | 6.2618E-04 | -5.2292E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.59 | mm | 0.00636 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.71 | mm | 0.0137 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.11 | mm | 0.0169 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
