# Miniature camera lens, 5 elements, 2.91 mm, f/2.08

- lens: US8810921B1/embodiment-1
- source: US8810921B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.91
- f_number: 2.08
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.91 mm at f/2.08, with a half field
of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.548 | 0.369 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.246 | 0.122 | air | asphere |
| 4 | 2.025 | 0.326 | 1.544 / 55.9 | element 2, asphere |
| 5 | 7.549 | 0.395 | air | asphere |
| 6 | -2.632 | 0.299 | 1.64 / 23.3 | element 3, asphere |
| 7 | -10.586 | 0.101 | air | asphere |
| 8 | -2.299 | 0.63 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.765 | 0.04 | air | asphere |
| 10 | 1.628 | 0.447 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.658 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.506 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.3697 | 1.9712E-01 | 7.6942E-03 | -3.0998E+00 | 1.5929E+01 | -4.2524E+01 | 5.7294E+01 | -3.1203E+01 |
| 3 | -1 | -1.9623E-01 | -7.3631E-01 | 3.0241E+00 | -9.9327E+00 | 1.6669E+01 | -1.1527E+01 | 1.5444E+00 |
| 4 | -0.50516 | -1.8535E-01 | -6.3695E-01 | 2.3473E+00 | -8.9043E+00 | 1.7761E+01 | -1.3797E+01 | 2.8006E+00 |
| 5 | 6.2499 | -1.0711E-01 | -3.8814E-01 | 1.1084E+00 | -4.3737E+00 | 1.0797E+01 | -1.1725E+01 | 4.6723E+00 |
| 6 | -16.416 | -3.9834E-01 | -6.0927E-01 | 2.3937E+00 | -8.7437E+00 | 2.3195E+01 | -2.8714E+01 | 1.2992E+01 |
| 7 | 62.306 | -1.2739E-01 | 6.1926E-01 | -4.0189E+00 | 9.0409E+00 | -9.2392E+00 | 4.4608E+00 | -8.1525E-01 |
| 8 | 0.6541 | 1.399E-01 | 1.1181E+00 | -6.3056E+00 | 1.324E+01 | -1.3684E+01 | 7.0892E+00 | -1.4871E+00 |
| 9 | -3.5244 | -3.1322E-01 | 4.4442E-01 | -4.7095E-01 | 1.5607E-01 | 3.6547E-01 | -3.4147E-01 | 8.0665E-02 |
| 10 | -0.27934 | -4.8125E-01 | 3.3483E-01 | -1.6646E-01 | 6.3835E-02 | -1.9696E-02 | 4.1469E-03 | -4.209E-04 |
| 11 | -4.0335 | -2.133E-01 | 1.7834E-01 | -1.102E-01 | 4.6072E-02 | -1.2181E-02 | 1.8141E-03 | -1.157E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.91 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.72 | mm | 0.0618 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.98 | mm | 0.0398 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.56 | mm | 0.0445 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.84 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.43 | mm | 0.0194 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
