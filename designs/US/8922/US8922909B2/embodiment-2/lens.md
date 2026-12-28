# Miniature camera lens, 5 elements, 3.56 mm, f/2.3

- lens: US8922909B2/embodiment-2
- source: US8922909B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.3
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.56 mm at f/2.3, with a
half field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.225 | 0.462 | 1.544 / 55.9 | element 1, asphere |
| 2 | -5.766 | -0.037 | air | asphere |
| 3 | infinity | 0.104 | air | stop |
| 4 | 1.946 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.142 | 0.34 | air | asphere |
| 6 | -36.661 | 0.562 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.299 | 0.447 | air | asphere |
| 8 | -0.617 | 0.32 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.051 | 0.03 | air | asphere |
| 10 | 1.288 | 1.077 | 1.535 / 55.7 | element 5, asphere |
| 11 | 2.015 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.081653 | -2.3778E-02 | -2.4824E-02 | -1.3837E-02 | -8.8738E-02 | 2.0966E-01 | -2.2964E-01 | 7.1422E-02 |
| 2 | 3 | 8.353E-03 | 2.1303E-02 | -7.1084E-02 | -1.6692E-01 | 1.2529E-01 | 3.8258E-01 | -4.1985E-01 |
| 4 | -15.293 | 5.8783E-02 | 1.3571E-03 | -6.6352E-02 | 3.5704E-02 | -2.4991E-02 | -6.2266E-02 | 9.3994E-02 |
| 5 | -5.0817 | 9.8192E-02 | 2.968E-02 | -4.0958E-01 | 1.5179E+00 | -2.8963E+00 | 2.6734E+00 | -9.4575E-01 |
| 6 | -20 | -3.9138E-02 | 7.836E-03 | 2.7004E-02 | 1.3182E-02 | -9.0889E-04 | 1.6702E-01 | -1.2946E-01 |
| 7 | 3.092 | 3.7574E-02 | -1.3289E-01 | 4.4631E-01 | -6.8889E-01 | 6.1427E-01 | -2.3058E-01 | 4.2667E-02 |
| 8 | -3.76 | -2.4507E-01 | 2.724E-01 | -4.6102E-02 | -4.4372E-02 | 9.0807E-03 | 2.5005E-02 | -1.204E-02 |
| 9 | -0.75294 | 9.7868E-02 | 2.8868E-03 | 3.4716E-02 | -1.3598E-03 | -4.5951E-03 | -1.5202E-03 | 6.9837E-04 |
| 10 | -14.088 | -1.1142E-01 | 5.7981E-02 | -3.0555E-02 | 1.0399E-02 | -1.6411E-03 | 7.4194E-05 | 3.5469E-06 |
| 11 | -9.8363 | -5.1064E-02 | 1.285E-02 | -4.1512E-03 | 5.6347E-04 | 6.036E-06 | -1.2173E-05 | 1.1103E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.93 | mm | 0.0394 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
