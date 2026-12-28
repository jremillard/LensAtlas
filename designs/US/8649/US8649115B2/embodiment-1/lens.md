# Wide-angle lens, 5 elements, 2.83 mm, f/2.55

- lens: US8649115B2/embodiment-1
- source: US8649115B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.55
- half_field_deg: 45.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.83 mm at f/2.55, with a half field of
45.3 degrees.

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
- Half field: 45.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.008 | air | stop |
| 2 | 3.548 | 0.568 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.152 | 0.154 | air | asphere |
| 4 | -34.168 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | -100 | 0.199 | air | asphere |
| 6 | -1.779 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | -5.062 | 0.184 | air | asphere |
| 8 | -1.756 | 0.604 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.642 | 0.05 | air | asphere |
| 10 | 1.16 | 0.35 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.532 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.607 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -21.364 | -3.4793E-02 | -2.2251E-01 | 7.7268E-02 | -4.8894E-01 | 3.3207E-02 | -7.8812E-02 |
| 3 | -1 | -3.6692E-01 | -1.0894E-01 | 2.9003E-01 | -2.5628E-01 | -2.8744E-01 | 1.4813E-01 |
| 4 | -1 | -3.3558E-01 | -5.6043E-01 | 6.955E-01 | -6.5552E-01 | 9.6871E-01 | -3.2518E-01 |
| 5 | -1 | -1.9653E-02 | -5.9161E-01 | 4.5847E-01 | -3.6256E-01 | 1.5349E-01 | 1.8598E-01 |
| 6 | -8.3936 | -9.028E-02 | -7.092E-02 | -1.1506E-01 | 3.8508E-01 | -1.8048E-01 | 0 |
| 7 | -1.3911 | 4.2634E-02 | -1.0897E-01 | 1.4787E-01 | -5.429E-03 | -5.3279E-02 | 0 |
| 8 | 0.94292 | 1.5118E-01 | 1.3017E-01 | -2.5371E-01 | 2.5531E-01 | -1.2488E-01 | 2.3716E-02 |
| 9 | -3.2841 | -2.8096E-01 | 2.7367E-01 | -1.4356E-01 | 6.1737E-02 | 5.8887E-03 | -4.571E-03 |
| 10 | -4.6737 | -6.9165E-02 | 1.7111E-02 | -3.6355E-03 | 1.1181E-04 | 1.4122E-04 | -1.7252E-05 |
| 11 | -3.7985 | -7.5496E-02 | 2.8606E-02 | -9.8847E-03 | 2.1546E-03 | -2.7442E-04 | 1.5383E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.16 | mm | 0.0253 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -81.24 | mm | 0.65 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.42 | mm | 0.0354 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.56 | mm | 0.0125 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.25 | mm | 0.018 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
