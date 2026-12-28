# Miniature camera lens, 5 elements, 3.56 mm, f/2.57

- lens: US8537472B2/embodiment-11
- source: US8537472B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.57
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.56 mm at f/2.57, with a
half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7448 | 0.374 | 1.544 / 55.9 | element 1, asphere |
| 2 | -8.9765 | -0.025 | air | asphere |
| 3 | infinity | 0.579 | air | stop |
| 4 | -16.5234 | 0.445 | 1.544 / 55.9 | element 2, asphere |
| 5 | -5.6921 | 0.11 | air | asphere |
| 6 | -2.04509 | 0.332 | 1.64 / 23.3 | element 3, asphere |
| 7 | -7.4368 | 0.11 | air | asphere |
| 8 | -12.3449 | 1.159 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.87167 | 0.05 | air | asphere |
| 10 | 4.1936 | 0.652 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.81613 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.86629 | -4.14216E-02 | 8.76954E-03 | -2.35707E-01 | 4.72873E-01 | -6.59297E-01 | 3.12937E-01 |
| 2 | -1 | -6.46588E-02 | 1.93973E-03 | -6.80948E-01 | 2.68364E+00 | -4.90529E+00 | 3.27789E+00 |
| 4 | -1 | -1.54525E-01 | -3.1845E-03 | -1.69103E-01 | 7.73482E-02 | -2.51003E-01 | 2.31033E-01 |
| 5 | -1 | -1.45369E-01 | -7.26345E-02 | -2.80395E-02 | -3.99988E-03 | 4.14871E-02 | 2.6808E-06 |
| 6 | -0.635145 | -2.22699E-02 | -3.52309E-02 | -2.71195E-02 | 5.05726E-02 | 3.22696E-02 | -2.6398E-02 |
| 7 | 3 | -2.73353E-03 | 1.50378E-02 | -1.83135E-02 | 3.98933E-03 | -3.53371E-03 | 1.87137E-03 |
| 8 | -1 | -4.85461E-04 | 1.73644E-02 | -1.92351E-02 | 1.46427E-02 | -5.62817E-03 | 1.01877E-03 |
| 9 | -3.43512 | -9.00316E-02 | 4.0353E-02 | -1.17181E-02 | 5.29607E-03 | -8.72365E-05 | -1.84181E-04 |
| 10 | -1.27247 | -7.0305E-02 | -2.39576E-02 | 2.34705E-02 | -6.98602E-03 | 1.02045E-04 | 1.21897E-04 |
| 11 | -4.47058 | -5.98604E-02 | 1.39537E-02 | -2.63691E-03 | 2.7786E-04 | -4.31855E-05 | 5.56046E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.73 | mm | 0.126 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.52 | mm | 0.0362 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.69 | mm | 0.0135 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.03 | mm | 0.0162 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
