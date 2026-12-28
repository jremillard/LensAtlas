# Camera lens, 5 elements, 11.21 mm, f/2.95

- lens: US10310230B2/embodiment-8
- source: US10310230B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.21
- f_number: 2.95
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.21 mm at f/2.95, with a half field of 14.6 degrees.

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
- Half field: 14.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.33 | air | stop |
| 2 | 3.811 | 1.8 | 1.545 / 56.1 | element 1, asphere |
| 3 | -7.011 | 0.115 | air | asphere |
| 4 | -3.696 | 0.44 | 1.614 / 26 | element 2, asphere |
| 5 | 10.334 | 0.506 | air | asphere |
| 6 | 3.626 | 1.077 | 1.614 / 26 | element 3, asphere |
| 7 | 3.735 | 0.075 | air | asphere |
| 8 | 3.801 | 1.784 | 1.661 / 20.3 | element 4, asphere |
| 9 | 5.132 | 0.726 | air | asphere |
| 10 | 9.369 | 0.524 | 1.566 / 37.4 | element 5, asphere |
| 11 | 5.856 | 0.05 | air | asphere |
| 12 | infinity | 1.21 | air |  |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 2.747 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.65123 | -2.3531E-03 | 3.4345E-04 | -3.2267E-04 | 3.5902E-05 | -4.9922E-06 | 0 | 0 |
| 3 | -1.1905 | 5.8572E-03 | 8.4286E-03 | -1.3639E-02 | 6.598E-03 | -1.4603E-03 | 1.2471E-04 | 0 |
| 4 | -1.1719 | 3.5891E-02 | -1.1461E-02 | 9.8496E-04 | 5.1384E-04 | 1.9743E-04 | -1.6798E-04 | 2.4452E-05 |
| 5 | -77.073 | -6.8504E-03 | -1.053E-02 | 1.719E-02 | -9.7951E-03 | 3.8482E-03 | -9.2099E-04 | 9.1179E-05 |
| 6 | -6.7722 | -3.8689E-02 | 4.3503E-03 | 7.077E-03 | -1.8561E-03 | 6.0843E-05 | 1.494E-05 | 0 |
| 7 | 1.1985 | -8.2139E-02 | 9.6271E-02 | -6.5228E-02 | 2.4708E-02 | -4.5176E-03 | 3.0406E-04 | 0 |
| 8 | 1.2886 | -4.5232E-02 | 8.3593E-02 | -6.3418E-02 | 2.408E-02 | -4.6173E-03 | 3.5019E-04 | 0 |
| 9 | 6.4088 | -2.2628E-03 | 2.2528E-02 | -1.415E-02 | 3.7677E-03 | -5.4794E-04 | 4.4442E-05 | 0 |
| 10 | 12.888 | -8.3814E-02 | 3.1371E-02 | -9.5718E-03 | 1.2679E-03 | -3.2862E-05 | 0 | 0 |
| 11 | -5.9649 | -7.2257E-02 | 2.5316E-02 | -8.6335E-03 | 1.6887E-03 | -1.6135E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.21 | mm | 0.0448 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.81 | mm | 0.0385 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 42.6 | mm | 0.341 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.47 | mm | 0.116 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -29.16 | mm | 0.233 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
