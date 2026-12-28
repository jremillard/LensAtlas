# Miniature camera lens, 5 elements, 8.7 mm, f/2.8

- lens: US10175458B2/embodiment-1
- source: US10175458B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.7
- f_number: 2.8
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.7 mm at f/2.8, with a half field of 16 degrees.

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
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.517 / 64.2 |  |
| 2 | infinity | 0.728 | air |  |
| 3 | infinity | -0.544 | air | stop |
| 4 | 2.422 | 1.159 | 1.545 / 56 | element 1, asphere |
| 5 | -8.705 | 0.173 | air | asphere |
| 6 | -3.316 | 0.44 | 1.639 / 23.3 | element 2, asphere |
| 7 | 1.952 | 0.026 | air | asphere |
| 8 | 1.393 | 0.87 | 1.66 / 20.4 | element 3, asphere |
| 9 | 6.25 | 0.209 | air | asphere |
| 10 | -4.219 | 0.387 | 1.66 / 20.4 | element 4, asphere |
| 11 | -11.583 | 0.344 | air | asphere |
| 12 | 2.703 | 0.358 | 1.544 / 56 | element 5, asphere |
| 13 | 2.547 | 0.3 | air | asphere |
| 14 | infinity | 5 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.15 | 1.517 / 64.2 |  |
| 17 | infinity | 0.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0.17277 | -7.5993E-03 | 5.735E-03 | -4.6931E-03 | 1.6438E-03 | -2.1852E-04 | 0 |
| 5 | 5.5236 | 2.8237E-02 | 5.515E-02 | -1.0651E-01 | 7.5159E-02 | -2.4002E-02 | 2.89E-03 |
| 6 | 0.77056 | 2.0711E-01 | -1.5041E-01 | 3.6322E-02 | 1.9783E-02 | -1.3318E-02 | 2.124E-03 |
| 7 | -0.62812 | 8.3297E-02 | -9.5206E-02 | 2.667E-02 | 8.4069E-03 | -4.4653E-03 | -5.0502E-05 |
| 8 | -0.4291 | -1.2554E-01 | 5.4731E-02 | -5.7145E-03 | -3.4473E-02 | 2.6884E-02 | -5.847E-03 |
| 9 | 9.8749 | -3.5765E-02 | -2.9067E-02 | 1.3443E-01 | -1.6086E-01 | 8.3122E-02 | -1.3921E-02 |
| 10 | 3.7447 | 1.6005E-01 | -6.3326E-02 | 6.6987E-02 | -9.9266E-02 | 6.5321E-02 | -1.505E-02 |
| 11 | -90 | 1.2604E-01 | 5.1947E-02 | -1.3381E-01 | 1.0893E-01 | -4.4459E-02 | 7.0162E-03 |
| 12 | -17.624 | -7.0369E-02 | 2.6102E-02 | -5.4556E-02 | 5.5006E-02 | -2.6435E-02 | 4.7166E-03 |
| 13 | -19.305 | -4.1117E-02 | -4.1814E-02 | 4.2887E-02 | -2.4027E-02 | 6.8681E-03 | -9.0605E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.86 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.27 | mm | 0.0822 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -421.78 | mm | 3.37 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
