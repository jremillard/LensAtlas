# Miniature camera lens, 5 elements, 2.93 mm, f/2.45

- lens: US8531786B2/table-7
- source: US8531786B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.45
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical system for imaging pickup".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.93 mm at f/2.45, with a half field
of 37 degrees.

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
| 1 | 2.72304 | 0.759 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.30766 | -0.057 | air | asphere |
| 3 | infinity | 0.153 | air | stop |
| 4 | 5.4325 | 0.245 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.95638 | 0.361 | air | asphere |
| 6 | -5.3175 | 0.307 | 1.634 / 23.8 | element 3, asphere |
| 7 | -24.2718 | 0.122 | air | asphere |
| 8 | -4.626 | 0.773 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.7042 | 0.214 | air | asphere |
| 10 | 11.2161 | 0.332 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.7251 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -31.6677 | 1.24548E-01 | -2.83818E-01 | 2.40834E-01 | -1.88144E-01 | 4.86402E-02 | -2.53314E-02 |
| 2 | -14.4139 | -8.33728E-02 | -1.39288E-01 | 1.32753E-01 | 6.48137E-03 | -8.08674E-02 | 9.99028E-03 |
| 4 | -5.22091 | -6.61497E-03 | -1.32288E-01 | 8.99122E-02 | -3.10314E-01 | 8.27201E-01 | -3.883E-01 |
| 5 | -7.75072 | -2.73383E-02 | -5.16571E-02 | -7.20615E-03 | -2.67737E-01 | 3.71524E-01 | -1.46766E-01 |
| 6 | -1 | -2.6939E-01 | -1.37821E-01 | 3.97675E-01 | -3.01206E-01 | 1.69579E-01 | -7.70694E-05 |
| 7 | -1 | -1.48112E-01 | -7.5065E-02 | 1.53121E-01 | -4.98822E-02 | 5.17079E-02 | -8.50233E-03 |
| 8 | 7.83609 | 5.89445E-02 | 6.307E-02 | -2.2074E-01 | 2.99179E-01 | -1.73208E-01 | 3.72027E-02 |
| 9 | -3.37338 | -1.52098E-01 | 1.78676E-01 | -1.15286E-01 | 6.81369E-02 | -1.71032E-02 | 3.76144E-04 |
| 10 | -1 | -7.41607E-02 | -5.00992E-02 | 4.27537E-02 | -6.38496E-03 | -2.34084E-03 | 5.86079E-04 |
| 11 | -5.14236 | -9.32363E-02 | 3.20367E-02 | -1.14222E-02 | 2.55215E-03 | -3.45562E-04 | 1.2906E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.42 | mm | 0.0194 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.84 | mm | 0.0387 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.81 | mm | 0.0865 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.43 | mm | 0.0114 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.48 | mm | 0.0118 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
