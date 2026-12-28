# Telephoto lens, 4 elements, 12.3 mm, f/3.6

- lens: US11940597B2/embodiment-8
- source: US11940597B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.3
- f_number: 3.6
- half_field_deg: 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens system,
imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 12.3 mm at f/3.6, with a half field of 9.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.625 | air |  |
| 2 | 2.617 | 2.5 | 1.544 / 55.9 | element 1, asphere |
| 3 | -10.524 | 0.03 | air | asphere |
| 4 | 23.415 | 0.827 | 1.839 / 23.9 | element 2, asphere |
| 5 | 1.823 | 0.33 | air | asphere |
| 6 | infinity | 0.2 | air | stop |
| 7 | 6.062 | 1.013 | 1.704 / 14 | element 3, asphere |
| 8 | 20.072 | 0.109 | air | asphere |
| 9 | 17.2 | 1.1 | 1.584 / 28.2 | element 4, asphere |
| 10 | -100 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 4.508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.037079 | -3.0083E-04 | 1.8716E-06 | -2.0284E-05 | -2.155E-05 | 1.2416E-05 | -2.2556E-06 | 0 |
| 3 | 0 | 3.6269E-02 | -8.9619E-02 | 1.4222E-01 | -1.1977E-01 | 5.6369E-02 | -1.5231E-02 | 1.9304E-03 |
| 4 | 0 | 2.0681E-03 | -5.8054E-02 | 9.2919E-02 | -6.0577E-02 | 1.312E-02 | 1.7719E-03 | -8.2882E-04 |
| 5 | -1.1687 | 8.915E-03 | -5.8307E-03 | 2.1259E-02 | 1.9508E-02 | 6.3503E-03 | -6.1589E-02 | 3.5625E-02 |
| 7 | 0 | 3.445E-02 | -1.4202E-02 | 1.339E-03 | 3.919E-02 | -3.428E-02 | 2.2093E-03 | 4.0198E-03 |
| 8 | 0 | 4.6515E-02 | -3.1379E-02 | 1.029E-02 | 6.456E-02 | -3.6504E-02 | -1.7447E-02 | 1.0948E-02 |
| 9 | 0 | 1.0745E-02 | -2.0807E-02 | -9.21E-03 | 9.8966E-02 | -8.1078E-02 | 1.601E-02 | 1.4588E-03 |
| 10 | 0 | -2.0278E-02 | 1.2707E-03 | -3.9188E-04 | 1.0269E-03 | 1.9862E-04 | -5.993E-04 | 1.6612E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.3 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.13 | mm | 0.033 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.98 | mm | 0.0958 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 25.2 | mm | 0.202 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
