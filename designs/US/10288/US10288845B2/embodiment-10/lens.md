# Camera lens, 5 elements, 12.02 mm, f/2.69

- lens: US10288845B2/embodiment-10
- source: US10288845B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.02
- f_number: 2.69
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 12.02 mm at f/2.69, with a half field of 12.4 degrees.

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
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.201 | 2.779 | 1.545 / 56 | element 1, asphere |
| 2 | -11.286 | -0.094 | air | asphere |
| 3 | infinity | 0.406 | air | stop |
| 4 | -5.181 | 0.546 | 1.639 / 23.3 | element 2, asphere |
| 5 | 5.746 | 0.127 | air | asphere |
| 6 | 3.714 | 0.355 | 1.544 / 56 | element 3, asphere |
| 7 | 3.704 | 0.856 | air | asphere |
| 8 | 11.584 | 0.35 | 1.544 / 56 | element 4, asphere |
| 9 | 4.045 | 0.05 | air | asphere |
| 10 | 3.28 | 0.518 | 1.66 / 20.4 | element 5, asphere |
| 11 | 7.88 | 0.501 | air | asphere |
| 12 | infinity | 0.625 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 3.925 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1813 | -2.3867E-03 | 2.0484E-03 | -1.414E-03 | 4.9329E-04 | -9.9942E-05 | 1.055E-05 | -4.7026E-07 |
| 2 | 15.392 | 3.1567E-02 | -3.1388E-02 | 1.8302E-02 | -7.1343E-03 | 1.6891E-03 | -2.1334E-04 | 1.0766E-05 |
| 4 | -35.754 | 1.0538E-01 | -1.4999E-01 | 1.3466E-01 | -7.5189E-02 | 2.4822E-02 | -4.3855E-03 | 3.1758E-04 |
| 5 | 12.164 | 2.2118E-01 | -3.4195E-01 | 1.9975E-01 | 1.0446E-01 | -2.0247E-01 | 9.7864E-02 | -1.6066E-02 |
| 6 | 3.8422 | 1.3176E-01 | -2.9368E-01 | 1.2595E-01 | 2.1841E-01 | -2.9513E-01 | 1.3432E-01 | -2.1632E-02 |
| 7 | 4.7569 | 6.3969E-03 | -6.9677E-02 | 1.6208E-02 | 1.0956E-01 | -1.3726E-01 | 6.5935E-02 | -1.1542E-02 |
| 8 | 50.69 | 6.0327E-03 | -2.2023E-02 | 1.5812E-02 | -1.7281E-02 | 1.333E-02 | -4.3317E-03 | 4.8393E-04 |
| 9 | -99 | 1.1967E-01 | -2.1124E-01 | 3.1214E-01 | -3.1057E-01 | 1.7498E-01 | -5.0071E-02 | 5.6626E-03 |
| 10 | -10.695 | -8.8665E-03 | -6.7117E-03 | 7.3613E-02 | -1.049E-01 | 6.4105E-02 | -1.8042E-02 | 1.8883E-03 |
| 11 | 11.094 | -2.308E-02 | -8.1652E-03 | 2.5926E-02 | -2.2684E-02 | 9.5249E-03 | -1.7772E-03 | 8.6478E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.02 | mm | 0.0481 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.18 | mm | 0.0334 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 219.12 | mm | 1.75 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.61 | mm | 0.0929 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.15 | mm | 0.0652 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
