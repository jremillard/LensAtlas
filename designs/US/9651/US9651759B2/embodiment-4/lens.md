# Miniature camera lens, 6 elements, 3.21 mm, f/2.35

- lens: US9651759B2/embodiment-4
- source: US9651759B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.35
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens system,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.21 mm at f/2.35, with a half field of 41.8 degrees.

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
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.06 | air | stop |
| 2 | -245.761 | 0.2 | 1.535 / 55.7 | element 1, asphere |
| 3 | 38.629 | 0.2 | air | asphere |
| 4 | 1.952 | 0.661 | 1.535 / 55.7 | element 2, asphere |
| 5 | -3.103 | 0.1 | air | asphere |
| 6 | 36.569 | 0.232 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.297 | 0.548 | air | asphere |
| 8 | -6.683 | 0.494 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.981 | 0.152 | air | asphere |
| 10 | -0.877 | 0.235 | 1.661 / 20.4 | element 5, asphere |
| 11 | -1.061 | 0.1 | air | asphere |
| 12 | 1.339 | 0.831 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.929 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.126 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -90 | -1.8844E-01 | -8.7305E-02 | 6.5247E-02 | -3.233E-03 | -9.1908E-02 | 9.7886E-02 | 0 |
| 3 | -90 | -2.9105E-01 | -8.0384E-02 | 2.1605E-01 | -1.1871E-01 | 0 | 0 | 0 |
| 4 | -1.3117 | -5.7011E-02 | -7.6116E-02 | 9.5191E-02 | -3.5613E-02 | 0 | 0 | 0 |
| 5 | -71.624 | -7.7448E-02 | 1.1455E-01 | -9.7981E-02 | -2.9077E-02 | 6.2207E-02 | -2.1144E-02 | 0 |
| 6 | -90 | -1.2956E-01 | 1.926E-01 | 1.239E-02 | -1.2677E-01 | 5.923E-02 | -7.2536E-03 | 0 |
| 7 | -26.643 | -1.6066E-02 | 9.5234E-04 | 1.5244E-01 | -1.9E-01 | 1.0365E-01 | -2.4726E-02 | 0 |
| 8 | -3.4518 | -6.8239E-02 | 2.6766E-03 | -4.9058E-02 | -2.0331E-02 | 7.3729E-03 | 7.0103E-02 | -3.4023E-02 |
| 9 | 0.93187 | -8.0651E-02 | -1.6651E-02 | 1.6941E-02 | 2.9677E-02 | -5.77E-03 | -1.5956E-03 | 0 |
| 10 | -4.6853 | -1.6795E-01 | -2.6194E-02 | 1.5064E-01 | -4.7476E-02 | -1.2787E-02 | 2.5068E-03 | 8.9057E-04 |
| 11 | -0.54168 | 1.6335E-01 | -2.562E-02 | 4.056E-03 | 8.964E-03 | -9.4317E-04 | -1.7585E-03 | 7.8659E-04 |
| 12 | -13.906 | -8.5698E-02 | 4.9418E-02 | -4.0377E-02 | 2.1111E-02 | -5.9175E-03 | 8.5586E-04 | -5.0907E-05 |
| 13 | -4.8937 | -4.5092E-02 | 2.0528E-02 | -8.6045E-03 | 2.2616E-03 | -3.6352E-04 | 3.2835E-05 | -1.2702E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -62.38 | mm | 0.499 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.84 | mm | 0.0307 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.99 | mm | 0.0399 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.6 | mm | 0.125 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -19.42 | mm | 0.155 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
