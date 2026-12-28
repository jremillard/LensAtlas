# Miniature camera lens, 7 elements, 5.55 mm, f/1.93

- lens: US10444471B2/embodiment-10
- source: US10444471B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: 1.93
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image system lens assembly,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 5.55 mm at f/1.93, with a half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.638 | air | stop |
| 2 | 1.91 | 0.942 | 1.545 / 56 | element 1, asphere |
| 3 | -13.93 | 0.02 | air | asphere |
| 4 | 29.362 | 0.12 | 1.614 / 26 | element 2, asphere |
| 5 | 2.347 | 0.398 | air | asphere |
| 6 | 2.878 | 0.42 | 1.582 / 30.2 | element 3, asphere |
| 7 | 4.009 | 1.372 | air | asphere |
| 8 | 9.614 | 0.134 | 1.584 / 28.2 | element 4, asphere |
| 9 | -22.682 | 0.017 | air | asphere |
| 10 | 11.309 | 0.464 | 1.614 / 26 | element 5, asphere |
| 11 | 6.072 | 0.583 | air | asphere |
| 12 | 15.152 | 0.467 | 1.582 / 30.2 | element 6, asphere |
| 13 | 2.481 | 0.118 | air | asphere |
| 14 | 31.62 | 0.145 | 1.669 / 19.5 | element 7, asphere |
| 15 | -92.259 | 0.3 | air | asphere |
| 16 | infinity | 0.145 | 1.517 / 64.2 |  |
| 17 | infinity | 0.258 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.31013 | 2.1881E-03 | 3.561E-03 | -5.1948E-03 | 5.8231E-03 | -3.0208E-03 | 6.6089E-04 | 0 |
| 3 | 81.962 | -1.6443E-02 | 4.8906E-02 | -3.5229E-02 | 1.0993E-02 | 5.2297E-04 | -6.6536E-04 | 0 |
| 4 | 90 | -4.1687E-02 | 9.1543E-02 | -8.455E-02 | 4.0337E-02 | -8.206E-03 | -2.7827E-05 | 0 |
| 5 | -6.2037 | 3.6526E-02 | 3.9555E-02 | -2.9674E-02 | 5.0454E-03 | 1.1503E-02 | -5.5157E-03 | 0 |
| 6 | -27.056 | 7.2653E-02 | -1.3816E-01 | 1.7035E-01 | -1.2203E-01 | 5.4797E-02 | -9.9734E-03 | 0 |
| 7 | -45.778 | 1.2319E-02 | -7.2921E-02 | 8.1958E-02 | -4.0077E-02 | 7.9919E-03 | 2.1191E-03 | 0 |
| 8 | -90 | -7.9036E-02 | -1.475E-02 | 2.0815E-02 | -5.7094E-03 | -2.0883E-04 | 0 | 0 |
| 9 | 69.967 | 3.043E-03 | 1.3545E-02 | -6.403E-03 | 6.776E-03 | -2.3282E-03 | 0 | 0 |
| 10 | 29.185 | 7.2177E-03 | 2.3074E-02 | -3.3748E-02 | 1.5334E-02 | -2.2553E-03 | 0 | 0 |
| 11 | -81.172 | -4.902E-02 | -1.5699E-02 | 1.4764E-02 | -7.824E-03 | 1.958E-03 | 0 | 0 |
| 12 | 78.857 | -2.0603E-01 | 7.8691E-02 | -2.2819E-02 | 1.0142E-02 | -7.824E-03 | 3.318E-03 | -5.0404E-04 |
| 13 | -1.8865 | -1.6607E-01 | 6.5637E-02 | -2.2293E-02 | 3.686E-03 | 4.554E-05 | -8.2339E-05 | 5.1111E-06 |
| 14 | 34.255 | -1.3542E-02 | 5.1778E-03 | 1.0369E-02 | -1.0762E-02 | 4.3924E-03 | -8.3901E-04 | 6.1958E-05 |
| 15 | -82.36 | -3.8778E-02 | 4.2051E-02 | -8.5547E-03 | -4.0461E-03 | 2.7258E-03 | -5.889E-04 | 4.5467E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.15 | mm | 0.0252 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.16 | mm | 0.0333 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.41 | mm | 0.123 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.57 | mm | 0.0926 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.11 | mm | 0.177 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.16 | mm | 0.0413 | printed | TABLE-US-00027 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 35.23 | mm | 0.282 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
