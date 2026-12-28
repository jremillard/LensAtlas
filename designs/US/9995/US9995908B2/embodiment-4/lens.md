# Miniature camera lens, 4 elements, 3.44 mm, f/2.06

- lens: US9995908B2/embodiment-4
- source: US9995908B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.44
- f_number: 2.06
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.44 mm at f/2.06, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.207 | air | stop |
| 2 | 1.481 | 0.582 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.324 | 0.055 | air | asphere |
| 4 | infinity | 0.316 | air |  |
| 5 | -2.114 | 0.353 | 1.66 / 20.4 | element 2, asphere |
| 6 | -5.549 | 0.202 | air | asphere |
| 7 | 1.702 | 0.315 | 1.544 / 55.9 | element 3, asphere |
| 8 | 3.484 | 0.735 | air | asphere |
| 9 | 1.255 | 0.447 | 1.544 / 55.9 | element 4, asphere |
| 10 | 0.953 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.405 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.177 | 1.7171E-02 | 7.6271E-02 | -2.2748E-01 | 7.7852E-02 | 2.6046E-01 | -3.3094E-01 | 0 |
| 3 | 52.984 | -6.848E-02 | -5.6463E-01 | 2.2193E+00 | -6.0792E+00 | 7.9743E+00 | -4.1403E+00 | 0 |
| 5 | -36.517 | -6.0429E-01 | 1.0131E+00 | -2E+00 | 3.1049E+00 | -1.9223E+00 | 1.9242E-01 | 0 |
| 6 | -89.999 | -2.2874E-01 | -2.7299E-01 | 1.7652E+00 | -3.1434E+00 | 3.0567E+00 | -1.16E+00 | 0 |
| 7 | -0.97081 | -1.0406E-01 | 3.1277E-02 | -1.9675E-02 | 1.5188E-02 | -6.5512E-03 | 1.3616E-03 | -1.0885E-04 |
| 8 | -88.963 | 1.8939E-01 | -2.156E-01 | 1.3492E-01 | -4.991E-02 | 1.0726E-02 | -1.2378E-03 | 5.8247E-05 |
| 9 | -2.4697 | -3.1905E-01 | 1.8909E-01 | -1.1037E-01 | 4.9041E-02 | -1.2545E-02 | 1.6511E-03 | -8.7582E-05 |
| 10 | -2.6273 | -2.2906E-01 | 1.4703E-01 | -7.4341E-02 | 2.3913E-02 | -4.5978E-03 | 4.8556E-04 | -2.155E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.76 | mm | 0.0461 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.2 | mm | 0.122 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
