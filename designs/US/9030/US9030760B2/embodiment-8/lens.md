# Miniature camera lens, 4 elements, 1.61 mm, f/2.28

- lens: US9030760B2/embodiment-8
- source: US9030760B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.61
- f_number: 2.28
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.61 mm at f/2.28, with a half field of
37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop |
| 2 | 0.932 | 0.28 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.204 | 0.108 | air | asphere |
| 4 | 1.965 | 0.2 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.133 | 0.128 | air | asphere |
| 6 | 23.156 | 0.506 | 1.514 / 56.8 | element 3, asphere |
| 7 | -0.328 | 0.044 | air | asphere |
| 8 | -5.787 | 0.2 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.41 | 0.4 | air | asphere |
| 10 | infinity | 0.175 | 1.517 / 64.2 |  |
| 11 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.22491 | -1.5597E-01 | 1.0116E-01 | -4.0046E+00 | 9.0551E+00 | -1.8636E+03 | 2.7761E+04 | -1.1216E+05 |
| 3 | -90 | -1.3493E-01 | -1.7198E+01 | 2.5236E+02 | -2.6601E+03 | 1.4747E+04 | -3.4502E+04 | 8.8851E+03 |
| 4 | -11.827 | -2.4231E+00 | -1.1817E+00 | -2.6506E+01 | 5.5382E+01 | 2.5221E+02 | 7.8574E+03 | -3.821E+04 |
| 5 | -1.1652 | -1.4564E+00 | 3.5962E+00 | -3.5568E+01 | 1.7556E+02 | -2.8002E+02 | -2.6347E+02 | 9.311E+02 |
| 6 | 90 | -4.5659E-01 | 1.5833E+01 | -1.4347E+02 | 8.0166E+02 | -2.6938E+03 | 4.9293E+03 | -3.8117E+03 |
| 7 | -4.7148 | -3.3303E+00 | 3.3432E+01 | -2.18E+02 | 8.7567E+02 | -1.8849E+03 | 2.0133E+03 | -8.4543E+02 |
| 8 | 33.565 | 9.2147E-01 | -1.0301E+01 | 3.904E+01 | -8.0498E+01 | 9.949E+01 | -6.7752E+01 | 1.9097E+01 |
| 9 | -6.7286 | -4.2857E-01 | -2.0615E-01 | 1.4115E+00 | -1.6911E+00 | 2.0971E-01 | 8.5157E-01 | -4.0528E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.61 | mm | 0.00644 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.63 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.71 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
