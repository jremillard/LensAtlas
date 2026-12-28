# Miniature camera lens, 4 elements, 4.08 mm, f/2.9

- lens: US9753247B2/embodiment-8
- source: US9753247B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: 2.9
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
image capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.08 mm at f/2.9, with a half field of 33.6 degrees.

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
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.456 | 0.576 | 1.544 / 55.9 | element 1, asphere |
| 2 | -9.492 | -0.025 | air | asphere |
| 3 | infinity | 0.705 | air | stop |
| 4 | -0.618 | 0.314 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.064 | 0.101 | air | asphere |
| 6 | 1.222 | 0.517 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.728 | 0.218 | air | asphere |
| 8 | -196.078 | 0.613 | 1.535 / 55.7 | element 4, asphere |
| 9 | -31.437 | 1.5 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.534 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | -5.549E-02 | -4.4311E-02 | -2.7711E-02 | -6.3651E-02 | 0 | 0 |
| 2 | -3.5724 | -1.393E-01 | -8.6442E-02 | 4.1343E-02 | 2.3308E-03 | 0 | 0 |
| 4 | -2.9544 | -4.6694E-01 | 7.3405E-01 | 2.701E-01 | -6.1656E-01 | 1.2522E-02 | 6.4333E-04 |
| 5 | -0.92298 | -2.9457E-02 | 2.981E-01 | 1.2669E-01 | -1.4896E-01 | -1.3754E-02 | 4.6965E-03 |
| 6 | -10 | 8.0993E-03 | -4.2436E-03 | 2.7266E-03 | -3.9808E-04 | -4.2901E-05 | 0 |
| 7 | -6.9448 | -1.2939E-02 | 1.0595E-02 | -4.3703E-03 | 7.3595E-04 | -9.2498E-05 | 0 |
| 8 | -10 | 5.8031E-02 | -6.1571E-03 | -1.323E-03 | 5.4762E-04 | -7.4937E-05 | 0 |
| 9 | -10 | 1.8161E-02 | 7.9699E-04 | 9.7079E-04 | 1.0803E-05 | -4.7852E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0163 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.65 | mm | 0.0292 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.14 | mm | 0.0251 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 69.89 | mm | 0.559 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
