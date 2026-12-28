# Miniature camera lens, 5 elements, 3.17 mm, f/2.26

- lens: US10222516B2/embodiment-8
- source: US10222516B2
- example: Embodiment 8, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.17
- f_number: 2.26
- half_field_deg: 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Light blocking sheet, light
blocking element, optical element, imaging lens assembly and lens module". It has 5 elements and 10
aspheric surfaces. The focal length is 3.17 mm at f/2.26, with a half field of 42.4 degrees.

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
- Half field: 42.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.201 | air | stop |
| 2 | 1.126 | 0.424 | 1.544 / 56 | element 1, asphere |
| 3 | 4.933 | 0.056 | air | asphere |
| 4 | -8.762 | 0.232 | 1.66 / 20.4 | element 2, asphere |
| 5 | 19.192 | 0.309 | air | asphere |
| 6 | -7.618 | 0.303 | 1.544 / 56 | element 3, asphere |
| 7 | -78.511 | 0.354 | air | asphere |
| 8 | 3.304 | 0.459 | 1.534 / 45.3 | element 4, asphere |
| 9 | -3.2 | 0.472 | air | asphere |
| 10 | -2.868 | 0.32 | 1.544 / 56 | element 5, asphere |
| 11 | 1.951 | 0.25 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.317189 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.4877 | 2.6592E-01 | -6.7165E-02 | -4.3283E-01 | 8.7853E-01 | -1.8386E+00 | 0 | 0 |
| 3 | -16.277 | -2.4679E-01 | -5.2422E-01 | 2.8278E+00 | -5.7696E+00 | 3.7863E+00 | 0 | 0 |
| 4 | -28.744 | -1.7788E-01 | 6.9068E-01 | 1.4463E-01 | -1.4589E+00 | 1.7466E+00 | 0 | 0 |
| 5 | 59.497 | 6.0773E-02 | 1.0087E+00 | -9.7445E-01 | 6.6191E-01 | 6.3247E-01 | 0 | 0 |
| 6 | -98.999 | -6.0353E-01 | 1.6035E+00 | -7.0008E+00 | 1.8586E+01 | -2.4381E+01 | 1.2677E+01 | 0 |
| 7 | -98.997 | -5.34E-01 | 7.3794E-01 | -1.6259E+00 | 2.3264E+00 | -1.3544E+00 | 2.5963E-01 | -2.1567E-04 |
| 8 | -1.604 | -9.8591E-02 | 5.238E-02 | -1.2799E-01 | 9.1951E-02 | -2.7488E-02 | 3.8219E-03 | 0 |
| 9 | -30.334 | -2.9705E-02 | 9.5658E-02 | -1.1032E-01 | 6.2581E-02 | -1.8643E-02 | 2.7781E-03 | -1.6281E-04 |
| 10 | -0.67384 | -4.7129E-01 | 4.5535E-01 | -1.9593E-01 | 5.0618E-02 | -8.5697E-03 | 9.2119E-04 | -4.8198E-05 |
| 11 | -20.802 | -2.0813E-01 | 1.4668E-01 | -6.2385E-02 | 1.5997E-02 | -2.5513E-03 | 2.4242E-04 | -1.0583E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.17 | mm | 0.0127 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.09 | mm | 0.0727 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.53 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
