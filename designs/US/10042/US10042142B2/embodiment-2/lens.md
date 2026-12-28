# Miniature camera lens, 3 elements, 4.464 mm, f/1

- lens: US10042142B2/embodiment-2
- source: US10042142B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.464
- f_number: 1
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 4.464 mm at
f/1, with a half field of 42.5 degrees.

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
- Half field: 42.499 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.802480611 | 8 | 1.661 / 20.4 | element 1, asphere |
| 2 | 2.140162426 | 6.059 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 10.28710123 | 4.991 | 1.565 / 58 | element 2, asphere |
| 5 | -9.906452863 | 1.16 | air | asphere |
| 6 | 4.168724603 | 5.718 | 1.565 / 58 | element 3, asphere |
| 7 | -3.28220893 | 0.45 | air | asphere |
| 8 | infinity | 0.85 | 1.517 / 64.13 |  |
| 9 | infinity | 0.398 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3861468 | 1.949817E-06 | 2.450018E-06 | -5.204611E-08 | 3.916305E-10 |
| 2 | -2.227273 | 1.832989E-02 | -4.666365E-04 | -2.340765E-05 | 5.492639E-06 |
| 4 | 1.304599 | -1.473781E-03 | -4.518104E-04 | 9.780758E-05 | -9.290948E-06 |
| 5 | 4.640326 | -6.661692E-03 | 6.672242E-04 | -4.100349E-05 | 1.013915E-06 |
| 6 | -6.46218 | 1.629476E-03 | -2.311219E-04 | 1.367521E-05 | -5.144767E-07 |
| 7 | -8.013691 | 1.151132E-03 | -8.395231E-05 | -7.723201E-07 | 3.979201E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.464 | mm | 0.0179 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.934501 | mm | 0.119 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.778144 | mm | 0.0782 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.485123 | mm | 0.0359 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.499 deg | 4.5 | mm | 0.09 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, distance to the image.
