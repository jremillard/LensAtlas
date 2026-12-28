# Miniature camera lens, 6 elements, 4.58 mm, f/2.83

- lens: US10495850B2/embodiment-3
- source: US10495850B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.58
- f_number: 2.83
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The
focal length is 4.58 mm at f/2.83, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.27 | 0.6 | 1.834 / 37.2 | element 1 |
| 2 | 2.614 | 1.15 | air |  |
| 3 | 5.273 | 2.59 | 1.806 / 40.9 | element 2 |
| 4 | -11.157 | 0.059 | air |  |
| 5 | infinity | 0.176 | air | stop |
| 6 | -200 | 0.442 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.339 | 0.201 | air | asphere |
| 8 | 4.521 | 1.414 | 1.544 / 56 | element 4, asphere |
| 9 | -2.48 | 0.571 | air | asphere |
| 10 | 4.503 | 0.445 | 1.584 / 28.2 | element 5, asphere |
| 11 | 3.498 | 1.026 | air | asphere |
| 12 | 2.934 | 0.569 | 1.584 / 28.2 | element 6, asphere |
| 13 | 1.583 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.621 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | -0.0039071 | -6.2363E-02 | 3.7339E-02 | -1.9988E-02 | -2.7777E-04 | 0 | 0 | 0 |
| 7 | -2.6283 | -8.036E-02 | 5.0712E-02 | -3.001E-02 | 1.4543E-02 | -3.9974E-03 | 0 | 0 |
| 8 | -37.997 | 1.5153E-02 | -2.5386E-02 | 9.5002E-03 | 6.2996E-04 | -5.426E-04 | 0 | 0 |
| 9 | -0.44433 | 6.5615E-03 | -2.3283E-02 | 1.7807E-02 | -9.4058E-03 | 2.4165E-03 | -1.9378E-04 | 0 |
| 10 | -19.438 | 3.4341E-02 | -2.4204E-02 | 6.8354E-03 | -2.763E-03 | 6.4894E-04 | -5.4705E-05 | 0 |
| 11 | -0.85728 | 5.7851E-04 | 8.9602E-03 | -1.1253E-02 | 4.1675E-03 | -7.4277E-04 | 6.6088E-05 | -2.3654E-06 |
| 12 | -21.181 | -7.0368E-02 | 1.2061E-02 | -4.0426E-04 | -4.7081E-05 | 2.2425E-06 | 7.0375E-08 | 0 |
| 13 | -6.141 | -4.1768E-02 | 9.7815E-03 | -1.8704E-03 | 2.452E-04 | -2.1263E-05 | 1.1054E-06 | -2.5432E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.58 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.67 | mm | 0.0774 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.78 | mm | 0.0382 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.14 | mm | 0.0411 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.17 | mm | 0.0254 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -32.09 | mm | 0.257 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
