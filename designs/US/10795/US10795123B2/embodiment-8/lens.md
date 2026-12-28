# Wide-angle lens, 6 elements, 1.08 mm, f/2

- lens: US10795123B2/embodiment-8
- source: US10795123B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.08
- f_number: 2
- half_field_deg: 71.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 8 aspheric surfaces. The focal
length is 1.08 mm at f/2, with a half field of 71.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.027 | 1.45 | 1.804 / 46.6 | element 1 |
| 2 | 4.815 | 2.448 | air |  |
| 3 | -9.796 | 1.849 | 1.544 / 55.9 | element 2, asphere |
| 4 | 3.76 | 2.968 | air | asphere |
| 5 | -33.303 | 3.5 | 1.639 / 23.5 | element 3, asphere |
| 6 | -5.06 | 2.649 | air | asphere |
| 7 | infinity | 0.066 | air | stop |
| 8 | 3.552 | 3.129 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.883 | 0.03 | 1.485 / 53.2 | element 5, asphere |
| 10 | -0.874 | 0.734 | 1.639 / 23.5 | element 6, asphere |
| 11 | -2.391 | 1 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.2 |  |
| 13 | infinity | 1.082 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -99 | 1.1303E-02 | -7.9505E-04 | 3.9757E-05 | -1.3604E-06 | 1.7841E-08 |
| 4 | -1.639 | 2.3514E-02 | -1.1352E-04 | -4.3422E-04 | 3.6166E-05 | -8.2585E-07 |
| 5 | 89.134 | -1.4624E-03 | 2.5245E-05 | -3.0266E-06 | 1.6269E-06 | 0 |
| 6 | -1.5829 | 1.8586E-04 | 7.3599E-05 | -1.6397E-06 | 1.0551E-06 | 0 |
| 8 | 0.031272 | 6.544E-03 | -4.0833E-03 | 4.9814E-03 | -1.8274E-03 | 0 |
| 9 | -0.64136 | -3.2261E-01 | 4.9255E-01 | -1.794E-01 | -2.9755E-02 | 2.5476E-02 |
| 10 | -0.81445 | -2.0461E-01 | 2.2445E-01 | -6.2575E-02 | -1.7054E-02 | 9.3746E-03 |
| 11 | -1.5964 | -5.5284E-04 | 8.5656E-03 | -1.6211E-03 | 1.785E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.08 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.23 | mm | 0.0658 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.77 | mm | 0.0382 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.91 | mm | 0.0713 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.66 | mm | 0.0213 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
