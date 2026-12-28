# Camera lens, 5 elements, 10.48 mm, f/2.6

- lens: US10545315B2/embodiment-11
- source: US10545315B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.48
- f_number: 2.6
- half_field_deg: 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 10.48 mm at f/2.6, with a half field of 14.9 degrees.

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
- Half field: 14.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.798 | air | stop |
| 2 | 2.793 | 1.642 | 1.545 / 56.1 | element 1, asphere |
| 3 | -118.779 | 0.1 | air | asphere |
| 4 | -10.757 | 0.35 | 1.65 / 21.5 | element 2, asphere |
| 5 | 4.373 | 0.75 | air | asphere |
| 6 | 3.133 | 1.147 | 1.66 / 20.4 | element 3, asphere |
| 7 | 14.528 | 0.318 | air | asphere |
| 8 | -7.457 | 0.452 | 1.65 / 21.5 | element 4, asphere |
| 9 | -100.925 | 0.683 | air | asphere |
| 10 | -11.94 | 0.965 | 1.559 / 40.4 | element 5, asphere |
| 11 | 23.946 | 1.41 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 2.068 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2857 | -2.6424E-03 | -1.7393E-03 | 1.0152E-03 | -4.4337E-04 | 8.779E-05 | -7.4898E-06 | 0 |
| 3 | -90 | 2.6021E-03 | -2.212E-03 | 2.692E-03 | -1.5363E-03 | 2.8361E-04 | -1.2293E-05 | 0 |
| 4 | 22.88 | 3.663E-02 | -1.5789E-02 | 8.5342E-03 | -3.332E-03 | 5.4095E-04 | -2.0229E-05 | 0 |
| 5 | -6.5829 | 3.7829E-02 | -9.1105E-03 | 3.5219E-03 | 6.6004E-04 | -9.7701E-04 | 1.8308E-04 | 0 |
| 6 | -0.098749 | -2.4803E-02 | 3.8452E-03 | -1.0777E-03 | 2.034E-03 | -8.2549E-04 | 8.7567E-05 | 0 |
| 7 | 50.584 | -6.9153E-02 | 3.4484E-03 | 1.9235E-02 | -1.132E-02 | 2.5213E-03 | -2.0791E-04 | 0 |
| 8 | -58.248 | -1.6129E-04 | 2.698E-02 | -2.8114E-02 | 2.1469E-02 | -1.3612E-02 | 4.3378E-03 | -5.051E-04 |
| 9 | -90 | 8.8939E-02 | 1.9816E-02 | -2.2144E-02 | 5.5771E-03 | -3.2832E-03 | 1.9273E-03 | -3.3685E-04 |
| 10 | -2.754 | -1.0753E-02 | 1.7748E-02 | -2.4147E-02 | 1.996E-02 | -9.1361E-03 | 2.1949E-03 | -2.0992E-04 |
| 11 | -14.934 | -2.1219E-02 | 3.9494E-03 | -2.2284E-03 | 9.3755E-04 | -2.3047E-04 | 2.7898E-05 | -1.1351E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.48 | mm | 0.0419 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.03 | mm | 0.0402 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.82 | mm | 0.0466 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.4 | mm | 0.0992 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.12 | mm | 0.113 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
