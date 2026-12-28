# Camera lens, 5 elements, 11.2 mm, f/3.05

- lens: US10310230B2/embodiment-7
- source: US10310230B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.2
- f_number: 3.05
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.2 mm at f/3.05, with a half field of 14.6 degrees.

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
| 2 | 3.61 | 1.8 | 1.545 / 56.1 | element 1, asphere |
| 3 | -6.635 | 0.104 | air | asphere |
| 4 | -3.57 | 0.4 | 1.601 / 29.4 | element 2, asphere |
| 5 | 5.617 | 0.374 | air | asphere |
| 6 | 3.113 | 1.769 | 1.567 / 40.2 | element 3, asphere |
| 7 | 5.083 | 0.05 | air | asphere |
| 8 | 4.346 | 0.929 | 1.661 / 20.3 | element 4, asphere |
| 9 | 6.867 | 0.694 | air | asphere |
| 10 | 18.672 | 0.485 | 1.574 / 37.1 | element 5, asphere |
| 11 | 5.612 | 0.05 | air | asphere |
| 12 | infinity | 1.21 | air |  |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 3.016 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.66276 | -1.7332E-03 | -1.0592E-04 | -1.9814E-04 | 2.1607E-05 | -9.3697E-06 | 0 | 0 |
| 3 | 0.69507 | 2.2509E-02 | -1.3309E-02 | -2.3458E-03 | 3.451E-03 | -9.6909E-04 | 8.8851E-05 | 0 |
| 4 | -1.084 | 6.4024E-02 | -5.4156E-02 | 3.0476E-02 | -1.1598E-02 | 3.2678E-03 | -5.9422E-04 | 4.7615E-05 |
| 5 | -88.223 | 6.2819E-02 | -1.0036E-01 | 8.746E-02 | -4.5996E-02 | 1.58E-02 | -3.0966E-03 | 2.5221E-04 |
| 6 | -5.079 | -1.2803E-02 | -8.3141E-03 | 2.8663E-03 | 2.9613E-03 | -1.2205E-03 | 1.2923E-04 | 0 |
| 7 | 1.5635 | -4.613E-02 | 4.49E-02 | -4.2778E-02 | 2.5724E-02 | -7.4905E-03 | 8.6649E-04 | 0 |
| 8 | 0.77367 | -4.207E-02 | 5.8539E-02 | -4.4215E-02 | 2.106E-02 | -5.5464E-03 | 5.8052E-04 | 0 |
| 9 | 12.783 | -3.0276E-02 | 4.0139E-02 | -1.6761E-02 | 3.7524E-03 | -1.0122E-03 | 1.8844E-04 | 0 |
| 10 | -68.774 | -1.3488E-01 | 4.9365E-02 | -8.2776E-03 | -2.2998E-03 | 8.6526E-04 | 0 | 0 |
| 11 | -8.8209 | -1.0406E-01 | 4.5678E-02 | -1.5659E-02 | 3.0159E-03 | -2.4525E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.57 | mm | 0.0366 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.58 | mm | 0.0286 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.69 | mm | 0.0855 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.63 | mm | 0.125 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.16 | mm | 0.113 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
