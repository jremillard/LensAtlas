# Wide-angle lens, 5 elements, 2.16 mm, f/2.4

- lens: US9235031B2/embodiment-6
- source: US9235031B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.16
- f_number: 2.4
- half_field_deg: 52.92
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Glory Science Co., Ltd. from the patent "Wide-angle image taking lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.16 mm at f/2.4, with a half field
of 52.92 degrees.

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
- Half field: 52.92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.8543 | 0.3 | 1.544 / 56.5 | element 1, asphere |
| 2 | 3.4137 | 0.41 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 4.3915 | 0.7 | 1.515 / 57 | element 2, asphere |
| 5 | -2.7294 | 0.07 | air | asphere |
| 6 | -5.6168 | 0.23 | 1.632 / 23 | element 3, asphere |
| 7 | -95 | 0.18 | air | asphere |
| 8 | -3.9399 | 1.02 | 1.544 / 56.5 | element 4, asphere |
| 9 | -0.7545 | 0.03 | air | asphere |
| 10 | 1.6393 | 0.47 | 1.632 / 23 | element 5, asphere |
| 11 | 0.6862 | 0.48 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 30 | 2.065E-01 | -6.0262E-02 | 5.0554E-02 | -2.0906E-02 | 4.8691E-02 | -5.6987E-03 |
| 2 | 7.1623 | 3.6892E-01 | -8.511E-02 | 1.2958E-02 | 7.5034E-01 | -5.4383E-02 | 6.3247E-05 |
| 4 | -26.124 | 3.4847E-02 | -3.1956E-01 | 9.3965E-01 | -2.5905E+00 | 3.7777E-02 | -8.4197E-03 |
| 5 | 10.523 | -5.0346E-01 | 1.2467E-01 | 2.4663E-02 | 2.8547E-03 | -8.3793E-02 | -4.0316E-03 |
| 6 | 30 | -5.5771E-01 | 6.0971E-02 | -9.5976E-02 | 3.8723E-01 | 8.8045E-02 | -4.1894E-03 |
| 7 | 30 | -7.4274E-02 | -1.8597E-02 | 6.0064E-02 | -7.103E-02 | 7.558E-03 | 1.4973E-02 |
| 8 | 13.541 | 6.3077E-02 | 6.6368E-02 | -1.1087E-01 | -1.2623E-01 | 2.673E-01 | -1.4195E-01 |
| 9 | -2.7442 | -1.7194E-01 | 5.8288E-02 | -2.8382E-02 | 5.0202E-03 | 3.0399E-03 | -4.8684E-03 |
| 10 | -1.1289 | -1.9918E-01 | 4.3709E-02 | -1.1233E-02 | 1.0411E-03 | 2.6616E-05 | -4.3396E-06 |
| 11 | -3.3277 | -9.2273E-02 | 2.6556E-02 | -6.2148E-03 | 8.4943E-04 | -6.25E-05 | 1.3911E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.16 | mm | 0.00864 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.73 | mm | 0.126 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.45 | mm | 0.0756 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.54 | mm | 0.0123 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.31 | mm | 0.0185 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
