# Camera lens, 5 elements, 11.3 mm, f/2.95

- lens: US10310230B2/embodiment-1
- source: US10310230B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.3
- f_number: 2.95
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.3 mm at f/2.95, with a half field of 14.6 degrees.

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
| 1 | infinity | 0.05 | air | stop |
| 2 | 3.68 | 1.89 | 1.545 / 56.1 | element 1, asphere |
| 3 | -10.853 | 0.266 | air | asphere |
| 4 | -4.102 | 0.665 | 1.614 / 26 | element 2, asphere |
| 5 | 14.286 | 0.604 | air | asphere |
| 6 | 3.558 | 0.791 | 1.614 / 26 | element 3, asphere |
| 7 | 6.032 | 0.103 | air | asphere |
| 8 | infinity | 0.05 | air |  |
| 9 | 12.139 | 1.884 | 1.661 / 20.3 | element 4, asphere |
| 10 | 14.285 | 0.655 | air | asphere |
| 11 | -33.506 | 0.529 | 1.566 / 37.4 | element 5, asphere |
| 12 | 10.999 | 1.26 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 2.503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.33065 | -1.5427E-03 | 3.7707E-04 | -3.3532E-04 | 3.8085E-05 | -2.7598E-06 | 0 | 0 |
| 3 | -3.528 | 5.7539E-03 | 8.5424E-03 | -1.3501E-02 | 6.5974E-03 | -1.4583E-03 | 1.2467E-04 | 0 |
| 4 | -1.1941 | 3.5148E-02 | -1.1335E-02 | 9.5068E-04 | 6.0018E-04 | 2.1666E-04 | -1.7625E-04 | 2.5424E-05 |
| 5 | 5.4384 | -6.8295E-03 | -1.0853E-02 | 1.7323E-02 | -9.9571E-03 | 3.8295E-03 | -8.7628E-04 | 8.4833E-05 |
| 6 | -7.5697 | -3.921E-02 | 3.0318E-03 | 6.527E-03 | -1.7134E-03 | 9.9917E-05 | 1.2709E-06 | 0 |
| 7 | -1.1485 | -8.6474E-02 | 9.5575E-02 | -6.4803E-02 | 2.4471E-02 | -4.6634E-03 | 3.2498E-04 | 0 |
| 9 | 9.3638 | -4.2916E-02 | 8.3574E-02 | -6.4022E-02 | 2.4092E-02 | -4.6007E-03 | 3.3736E-04 | 0 |
| 10 | -10 | -3.9341E-03 | 2.1186E-02 | -1.3902E-02 | 4E-03 | -5.87E-04 | 5.5005E-05 | 0 |
| 11 | 50 | -8.2298E-02 | 3.2416E-02 | -1.1031E-02 | 1.1179E-03 | 7.4587E-05 | 0 | 0 |
| 12 | 13.151 | -7.0622E-02 | 2.4896E-02 | -8.7848E-03 | 1.7315E-03 | -1.4828E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.29 | mm | 0.0423 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.12 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.6 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 90.67 | mm | 0.725 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.57 | mm | 0.117 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
