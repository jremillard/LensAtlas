# Miniature camera lens, 6 elements, 3.74 mm, f/2.6

- lens: US9651759B2/embodiment-1
- source: US9651759B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.6
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens system,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.74 mm at f/2.6, with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.894 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | -28.102 | 0.215 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 1.81 | 0.454 | 1.544 / 55.9 | element 2, asphere |
| 5 | 15.834 | 0.1 | air | asphere |
| 6 | 2.71 | 0.18 | 1.661 / 20.4 | element 3, asphere |
| 7 | 1.692 | 0.469 | air | asphere |
| 8 | -10.025 | 0.299 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.276 | 0.53 | air | asphere |
| 10 | -0.818 | 0.365 | 1.661 / 20.4 | element 5, asphere |
| 11 | -1.164 | 0.077 | air | asphere |
| 12 | 1.573 | 0.84 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.332 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -26.089 | -4.7564E-02 | 1.6282E-02 | -1.3479E-02 | 1.8845E-02 | -1.1845E-02 | 2.5814E-03 | 0 |
| 2 | 20 | -8.876E-02 | 5.9244E-02 | -1.5852E-02 | -1.4595E-03 | 0 | 0 | 0 |
| 4 | -2.2719 | -2.5441E-02 | -3.6007E-02 | 5.5618E-02 | -1.281E-01 | 0 | 0 | 0 |
| 5 | -90 | -1.3138E-01 | 5.0092E-02 | -5.8401E-02 | -8.1382E-02 | 5.774E-02 | -3.6405E-02 | 0 |
| 6 | -18.248 | -8.0694E-02 | 1.6444E-01 | -8.4675E-03 | -1.2712E-01 | 5.2761E-02 | 7.8168E-03 | 0 |
| 7 | -7.4714 | 4.9091E-02 | 3.8043E-02 | 1.3262E-01 | -1.9692E-01 | 1.0232E-01 | -2.2683E-02 | 0 |
| 8 | -13.881 | -9.4579E-02 | -2.746E-02 | 1.1715E-02 | 1.6826E-03 | 1.2973E-02 | 6.466E-02 | -3.8785E-02 |
| 9 | 2.4031 | 7.7355E-04 | -1.7016E-02 | 3.1364E-02 | 3.5511E-02 | -3.753E-03 | 5.903E-05 | 0 |
| 10 | -3.8686 | -6.0686E-02 | -2.6676E-02 | 1.1676E-01 | -4.654E-02 | -6.6649E-03 | 3.2906E-03 | 5.3306E-04 |
| 11 | -0.70553 | 1.187E-01 | -5.4613E-02 | 2.1434E-02 | 1.0691E-02 | -2.8427E-03 | -2.6029E-03 | 7.3541E-04 |
| 12 | -10.82 | -1.4046E-01 | 7.0224E-02 | -4.4092E-02 | 2.1161E-02 | -5.7903E-03 | 8.4021E-04 | -5.2173E-05 |
| 13 | -5.5683 | -5.9708E-02 | 2.3245E-02 | -8.7783E-03 | 2.2755E-03 | -3.8192E-04 | 3.623E-05 | -1.4472E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 25.81 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.33 | mm | 0.0586 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.34 | mm | 0.0427 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.2 | mm | 0.0576 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 70.38 | mm | 0.563 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
