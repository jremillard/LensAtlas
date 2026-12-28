# Miniature camera lens, 5 elements, 4.92 mm, f/2.25

- lens: US9411133B1/embodiment-8
- source: US9411133B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.92
- f_number: 2.25
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.92 mm at f/2.25, with a half field of 24.5 degrees.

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
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 1.603 | 0.695 | 1.544 / 55.9 | element 1, asphere |
| 3 | -10.368 | 0.035 | air | asphere |
| 4 | 7.128 | 0.527 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.648 | 0.491 | air | asphere |
| 6 | -100 | 0.25 | 1.544 / 55.9 | element 3, asphere |
| 7 | -8.162 | 0.856 | air | asphere |
| 8 | -1.809 | 0.301 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.74 | 0.045 | air | asphere |
| 10 | 1.236 | 0.4 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.11 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10253 | -7.1393E-03 | 2.8398E-02 | -4.4376E-02 | -3.4746E-02 | 8.6725E-02 | -4.1331E-02 | 0 |
| 3 | -72.599 | -5.0447E-02 | 1.4433E-01 | -8.6861E-02 | -2.1151E-02 | 4.1788E-02 | -1.9505E-02 | 0 |
| 4 | 11.072 | -1.2313E-01 | 2.0471E-01 | 3.3569E-02 | -2.5376E-01 | 1.9582E-01 | -5.3158E-02 | 0 |
| 5 | -4.1405 | -3.6384E-02 | 2.1781E-01 | -2.4767E-01 | 5.8509E-01 | -6.4001E-01 | 2.4702E-01 | 0 |
| 6 | 1 | -2.4235E-01 | 5.7736E-01 | -1.7628E+00 | 4.894E+00 | -6.5984E+00 | 4.2486E+00 | -1.0814E+00 |
| 7 | -85.266 | -1.4402E-01 | 2.1785E-01 | -1.4243E-01 | 6.0477E-01 | -6.2859E-01 | 1.7921E-01 | 0 |
| 8 | -55.479 | -1.0539E-01 | 1.4362E-01 | -7.2195E-02 | 3.5487E-02 | -2.5351E-02 | 1.0178E-02 | -1.4649E-03 |
| 9 | -0.45864 | 3.437E-02 | -1.5383E-01 | 2.8531E-01 | -2.0132E-01 | 6.9493E-02 | -1.1651E-02 | 7.3788E-04 |
| 10 | -18.517 | -3.3564E-01 | 9.5699E-02 | 3.9945E-02 | -2.4753E-02 | 4.6732E-03 | -3.7053E-04 | 1.1138E-05 |
| 11 | -8.7647 | -2.1543E-01 | 1.1507E-01 | -5.4818E-02 | 2.141E-02 | -5.6664E-03 | 8.334E-04 | -4.7748E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.92 | mm | 0.0197 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.49 | mm | 0.0279 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.32 | mm | 0.131 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.54 | mm | 0.0763 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 167.93 | mm | 1.34 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
