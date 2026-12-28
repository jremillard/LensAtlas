# Camera lens, 5 elements, 12.01 mm, f/2.69

- lens: US10288845B2/embodiment-11
- source: US10288845B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.01
- f_number: 2.69
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 12.01 mm at f/2.69, with a half field of 12.4 degrees.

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
| 1 | 3.191 | 2.695 | 1.545 / 56 | element 1, asphere |
| 2 | -12.183 | -0.095 | air | asphere |
| 3 | infinity | 0.435 | air | stop |
| 4 | -5.279 | 0.705 | 1.639 / 23.3 | element 2, asphere |
| 5 | 5.235 | 0.092 | air | asphere |
| 6 | 3.395 | 0.405 | 1.544 / 56 | element 3, asphere |
| 7 | 3.63 | 0.634 | air | asphere |
| 8 | 15.871 | 0.35 | 1.544 / 56 | element 4, asphere |
| 9 | 4.064 | 0.05 | air | asphere |
| 10 | 3.649 | 0.545 | 1.66 / 20.4 | element 5, asphere |
| 11 | 13.031 | 0.499 | air | asphere |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 4.122 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.19599 | -2.6802E-03 | 2.5687E-03 | -1.7762E-03 | 6.3572E-04 | -1.3185E-04 | 1.4273E-05 | -6.5183E-07 |
| 2 | 17.468 | 2.7225E-02 | -1.985E-02 | 7.7616E-03 | -2.2047E-03 | 3.8167E-04 | -2.7327E-05 | -2.1807E-07 |
| 4 | -30.78 | 8.1656E-02 | -9.4165E-02 | 7.2158E-02 | -3.6594E-02 | 1.1255E-02 | -1.846E-03 | 1.2166E-04 |
| 5 | 10.783 | 2.0891E-01 | -3.2159E-01 | 1.82E-01 | 1.0569E-01 | -1.9606E-01 | 9.4506E-02 | -1.547E-02 |
| 6 | 3.7985 | 1.3316E-01 | -2.9248E-01 | 1.2596E-01 | 2.1795E-01 | -2.9513E-01 | 1.3432E-01 | -2.1632E-02 |
| 7 | 4.8309 | -2.0964E-02 | 1.3009E-03 | -8.968E-02 | 2.2193E-01 | -2.1163E-01 | 9.2997E-02 | -1.5774E-02 |
| 8 | -23.229 | -2.506E-02 | 1.6788E-02 | -1.7816E-02 | 7.7995E-03 | -1.8301E-03 | 1.6261E-03 | -5.2514E-04 |
| 9 | -99 | 1.0126E-01 | -2.3031E-01 | 3.8674E-01 | -3.9845E-01 | 2.2421E-01 | -6.3451E-02 | 7.0542E-03 |
| 10 | -12.42 | -8.3408E-04 | -5.4117E-02 | 1.5845E-01 | -1.8646E-01 | 1.0641E-01 | -2.9226E-02 | 3.0774E-03 |
| 11 | 12.765 | -1.6554E-02 | -1.591E-02 | 2.9718E-02 | -2.1882E-02 | 7.5676E-03 | -9.2294E-04 | -2.8623E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.01 | mm | 0.048 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.95 | mm | 0.0396 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.01 | mm | 0.0321 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 59.98 | mm | 0.48 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.15 | mm | 0.0812 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.51 | mm | 0.0601 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
