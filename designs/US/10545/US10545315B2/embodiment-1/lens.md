# Camera lens, 5 elements, 10.06 mm, f/2.53

- lens: US10545315B2/embodiment-1
- source: US10545315B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.06
- f_number: 2.53
- half_field_deg: 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 10.06 mm at f/2.53, with a half field of 14.7 degrees.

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
- Half field: 14.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.808 | air | stop |
| 2 | 2.68 | 1.382 | 1.545 / 56.1 | element 1, asphere |
| 3 | 166.667 | 0.151 | air | asphere |
| 4 | -10.027 | 0.35 | 1.661 / 20.3 | element 2, asphere |
| 5 | 4.107 | 0.619 | air | asphere |
| 6 | 2.809 | 1.145 | 1.661 / 20.3 | element 3, asphere |
| 7 | 11.097 | 0.311 | air | asphere |
| 8 | 25.535 | 0.411 | 1.66 / 20.4 | element 4, asphere |
| 9 | 6.263 | 1.249 | air | asphere |
| 10 | -3.247 | 0.601 | 1.535 / 56.3 | element 5, asphere |
| 11 | -5.639 | 2.299 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.792 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.068143 | -1.2797E-03 | -1.3782E-04 | -6.7307E-05 | -1.1565E-04 | 5.9405E-05 | -1.0084E-05 | 0 |
| 3 | 99 | 1.0353E-02 | -8.5238E-03 | 5.8963E-03 | -2.3375E-03 | 3.3548E-04 | -1.0487E-05 | 0 |
| 4 | 18.08 | 3.3283E-02 | -1.5992E-02 | 1.0155E-02 | -3.9903E-03 | 6.368E-04 | -2.5252E-05 | 0 |
| 5 | -9.4425 | 3.2409E-02 | -5.4476E-03 | 4.5472E-03 | -1.2916E-03 | -1.5843E-04 | 6.9581E-05 | 0 |
| 6 | -0.44848 | -2.12E-02 | 3.4993E-03 | -1.1536E-03 | 1.3536E-03 | -6.0121E-04 | 5.8356E-05 | 0 |
| 7 | 24.912 | -6.8039E-02 | -1.9459E-03 | 1.9634E-02 | -1.1151E-02 | 2.5337E-03 | -2.1575E-04 | 0 |
| 8 | 29.588 | -1.2587E-02 | 1.3403E-02 | -2.1359E-02 | 2.8515E-02 | -2.203E-02 | 7.6117E-03 | -9.4089E-04 |
| 9 | -59.436 | 9.4191E-02 | 2.5158E-02 | -6.9367E-02 | 8.921E-02 | -6.6405E-02 | 2.408E-02 | -3.292E-03 |
| 10 | 0.028444 | -1.5451E-03 | 3.6235E-02 | -4.898E-02 | 3.5045E-02 | -1.3572E-02 | 2.5186E-03 | -1.6398E-04 |
| 11 | -53.476 | -4.6683E-02 | 3.5797E-02 | -3.0715E-02 | 1.6353E-02 | -5.2859E-03 | 9.1816E-04 | -6.7387E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.06 | mm | 0.0402 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.98 | mm | 0.0398 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.37 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.68 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.69 | mm | 0.126 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
