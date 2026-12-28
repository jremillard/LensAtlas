# Camera lens, 5 elements, 10.53 mm, f/2.85

- lens: US9989741B1/embodiment-1
- source: US9989741B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.53
- f_number: 2.85
- half_field_deg: 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 10.53 mm at f/2.85, with a half field of 15.7 degrees.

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
- Half field: 15.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.343 | air | stop |
| 2 | 3.958 | 1.49 | 1.545 / 56.1 | element 1, asphere |
| 3 | -5.73 | 0.104 | air | asphere |
| 4 | -3.43 | 2.377 | 1.584 / 28.2 | element 2, asphere |
| 5 | -7.873 | 0.05 | air | asphere |
| 6 | 13.723 | 0.4 | 1.559 / 40.4 | element 3, asphere |
| 7 | 10.186 | 0.05 | air | asphere |
| 8 | 2.545 | 0.552 | 1.584 / 28.2 | element 4, asphere |
| 9 | 2.01 | 0.477 | air | asphere |
| 10 | infinity | 0.591 | air |  |
| 11 | -100 | 0.656 | 1.559 / 40.4 | element 5, asphere |
| 12 | 19.758 | 1.2 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 3.007 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2545 | -1.0387E-03 | -1.4429E-03 | 1.0048E-03 | -9.9951E-04 | 4.4144E-04 | -9.9501E-05 | 8.5526E-06 |
| 3 | -0.65034 | 1.947E-02 | -8.6004E-03 | 4.307E-04 | -1.6681E-03 | 1.2011E-03 | -2.891E-04 | 2.4373E-05 |
| 4 | -0.39463 | 4.1134E-02 | -1.4745E-02 | 3.7882E-03 | -2.5684E-03 | 1.2862E-03 | -2.7678E-04 | 2.2432E-05 |
| 5 | 14.819 | 1.6688E-02 | 3.4714E-02 | -6.1853E-02 | 3.8666E-02 | -1.216E-02 | 1.9567E-03 | -1.1734E-04 |
| 6 | -88.709 | -2.0378E-02 | 7.302E-02 | -6.1694E-02 | 1.1359E-02 | 5.0385E-03 | -2.1406E-03 | 2.341E-04 |
| 7 | -38.493 | -8.4735E-02 | 1.5768E-01 | -1.0555E-01 | 1.1223E-02 | 1.4908E-02 | -6.1146E-03 | 7.2483E-04 |
| 8 | -5.251 | -4.7215E-02 | 1.0452E-01 | -1.0706E-01 | 5.6313E-02 | -2.0459E-02 | 5.4952E-03 | -7.8731E-04 |
| 9 | -2.1585 | -8.0495E-03 | -1.3551E-02 | 3.1165E-02 | -3.1009E-02 | 1.6205E-02 | -4.029E-03 | 3.5379E-04 |
| 11 | 90 | -5.3105E-02 | 3.2713E-03 | 4.0852E-03 | -3.7788E-03 | 1.8106E-03 | -3.3995E-04 | 2.2283E-05 |
| 12 | -47.773 | -4.4832E-02 | 5.3987E-03 | 7.3496E-04 | -1.3094E-03 | 5.6814E-04 | -1.1743E-04 | 9.7695E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.53 | mm | 0.0421 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.54 | mm | 0.0363 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.96 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -73.74 | mm | 0.59 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -26.44 | mm | 0.212 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -29.47 | mm | 0.236 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
