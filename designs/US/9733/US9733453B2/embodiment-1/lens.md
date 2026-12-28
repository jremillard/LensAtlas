# Miniature camera lens, 6 elements, 4.71 mm, f/2.25

- lens: US9733453B2/embodiment-1
- source: US9733453B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.71
- f_number: 2.25
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.71 mm at f/2.25, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.946 | 0.716 | 1.544 / 55.9 | element 1, asphere |
| 2 | 10.787 | 0.115 | air | asphere |
| 3 | infinity | 0.038 | air | stop |
| 4 | 4.028 | 0.277 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.139 | 0.38 | air | asphere |
| 6 | -33.05 | 0.48 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.842 | 0.045 | air | asphere |
| 8 | 6.135 | 0.261 | 1.544 / 55.9 | element 4, asphere |
| 9 | 5.492 | 0.523 | air | asphere |
| 10 | -1.129 | 0.33 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.497 | 0.05 | air | asphere |
| 12 | 2.352 | 1.431 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.346 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.504 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.12376 | -4.8953E-04 | 3.6053E-03 | -4.9337E-03 | -1.3998E-03 | 3.5748E-03 | -1.8484E-03 | 0 |
| 2 | -29.648 | -5.5703E-02 | 5.3408E-02 | -3.104E-02 | 5.0203E-03 | 5.8242E-04 | -3.9251E-04 | 0 |
| 4 | -30 | -8.8932E-02 | 8.8695E-02 | -1.7762E-02 | -2.4531E-02 | 1.9311E-02 | -4.5225E-03 | 0 |
| 5 | -8.7875 | 5.6313E-03 | 2.7231E-02 | 2.0834E-02 | -2.9247E-02 | 1.5494E-02 | -8.9284E-04 | 0 |
| 6 | -15.749 | -1.9923E-02 | -3.559E-02 | 2.5682E-02 | -4.9219E-02 | 3.577E-02 | 0 | 0 |
| 7 | 1.9052 | -2.602E-02 | -2.4936E-02 | -3.9548E-03 | 9.1131E-05 | 7.1888E-03 | 0 | 0 |
| 8 | 2.1589 | -6.9536E-02 | -1.8E-02 | 2.9052E-03 | 2.2083E-03 | 1.8215E-03 | 1.3757E-03 | -1.3361E-03 |
| 9 | -1 | -4.1072E-02 | -1.174E-02 | 4.8075E-03 | 1.9469E-03 | -8.3419E-04 | -9.5945E-05 | 0 |
| 10 | -5.2029 | -3.1473E-02 | 2.114E-03 | 1.5473E-02 | -4.4506E-03 | 4.7068E-05 | 1.0676E-04 | -1.2244E-05 |
| 11 | -0.8885 | 5.2415E-02 | -1.4562E-02 | 6.3355E-03 | 1.1385E-03 | -2.7117E-04 | -1.3595E-04 | 2.4027E-05 |
| 12 | -23.222 | -6.3026E-02 | 2.6051E-02 | -1.1264E-02 | 3.7636E-03 | -7.0301E-04 | 6.6366E-05 | -2.502E-06 |
| 13 | -7.2949 | -2.9256E-02 | 8.4586E-03 | -2.3987E-03 | 4.4706E-04 | -5.1986E-05 | 3.4192E-06 | -9.4722E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.71 | mm | 0.0188 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.24 | mm | 0.0339 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.57 | mm | 0.0606 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.94 | mm | 0.0635 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -112.29 | mm | 0.898 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.06 | mm | 0.0885 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 20.9 | mm | 0.167 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
