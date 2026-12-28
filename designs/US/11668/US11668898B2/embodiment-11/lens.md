# Wide-angle lens, 5 elements, 2.86 mm, f/1.88

- lens: US11668898B2/embodiment-11
- source: US11668898B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 1.88
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.86 mm at f/1.88, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.205 | air | stop |
| 2 | 1.449 | 0.499 | 1.544 / 56 | element 1, asphere |
| 3 | 3.71 | 0.293 | air | asphere |
| 4 | 90.621 | 0.387 | 1.544 / 56 | element 2, asphere |
| 5 | -6.536 | -0.171 | air | asphere |
| 6 | infinity | 0.347 | air |  |
| 7 | -3.125 | 0.311 | 1.705 / 14 | element 3, asphere |
| 8 | 11.926 | 0.101 | air | asphere |
| 9 | 6.022 | 0.712 | 1.559 / 40.4 | element 4, asphere |
| 10 | -0.693 | 0.127 | air | asphere |
| 11 | -232.249 | 0.33 | 1.544 / 56 | element 5, asphere |
| 12 | 0.668 | 0.7 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.0193 | 7.3002E-02 | 1.1309E-01 | -4.5595E-01 | 8.2118E-01 | -6.5047E-01 | 0 | 0 |
| 3 | -29.792 | 5.8687E-02 | -2.3432E-01 | 3.0653E-01 | -6.9312E-01 | 6.6106E-02 | 0 | 0 |
| 4 | 0 | -2.345E-01 | 6.8309E-01 | -5.8317E+00 | 1.8027E+01 | -3.0382E+01 | 1.8695E+01 | 0 |
| 5 | -90 | -2.2391E-01 | -2.8572E-01 | 5.356E-01 | -2.3826E+00 | 3.4024E+00 | -1.4939E+00 | 0 |
| 7 | 4.3558 | -2.6728E-01 | -3.3203E-01 | 2.176E+00 | -6.7983E+00 | 9.5258E+00 | -4.6761E+00 | 0 |
| 8 | -1 | -4.3563E-01 | 4.5522E-01 | -3.7603E-01 | 8.4752E-02 | 7.9352E-02 | -3.0864E-02 | 0 |
| 9 | 0.0049311 | -3.3079E-01 | 5.0955E-01 | -9.8686E-01 | 1.4264E+00 | -1.2702E+00 | 5.8679E-01 | -1.0542E-01 |
| 10 | -4.3065 | -2.955E-01 | 5.3001E-01 | -8.6487E-01 | 9.249E-01 | -5.2109E-01 | 1.449E-01 | -1.5839E-02 |
| 11 | 0 | -2.4055E-01 | 7.6282E-02 | 1.8613E-02 | -2.4161E-03 | -9.5933E-03 | 5.1562E-03 | -1.1769E-03 |
| 12 | -5.2822 | -1.837E-01 | 1.4852E-01 | -9.4476E-02 | 4.3165E-02 | -1.3591E-02 | 2.8355E-03 | -3.7156E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 1.3106E-04 | -5.8592E-06 |
| 12 | 2.7569E-05 | -8.8152E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.06 | mm | 0.0325 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.22 | mm | 0.0898 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.48 | mm | 0.0278 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.16 | mm | 0.00928 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.22 | mm | 0.00976 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
