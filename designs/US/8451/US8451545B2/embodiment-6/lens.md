# Miniature camera lens, 5 elements, 4.44 mm, f/3

- lens: US8451545B2/embodiment-6
- source: US8451545B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 3
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.44 mm at f/3, with a half
field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.804009 | 0.524 | 1.544 / 55.9 | element 1, asphere |
| 2 | 113.600087 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 6.346443 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.569306 | 0.56 | air | asphere |
| 6 | 10.272469 | 0.49 | 1.634 / 23.8 | element 3, asphere |
| 7 | 7.118337 | 0.47 | air | asphere |
| 8 | -19.029392 | 0.916 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.792057 | 0.196 | air | asphere |
| 10 | -1.484695 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.497125 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.694 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.860551 | -1.60172E-02 | 4.32136E-03 | 3.77047E-02 | -8.23865E-02 | 5.15429E-02 | 8.10507E-04 |
| 2 | 50 | -5.36724E-02 | 1.04231E-01 | 1.51298E-01 | -3.2986E-01 | -4.43656E-01 | 8.52567E-01 |
| 4 | 1.18679 | -2.0555E-01 | 3.31699E-01 | -1.76025E-01 | -3.9897E-01 | 4.29156E-01 | -1.13058E-02 |
| 5 | 2.85522 | -1.97878E-01 | 2.28309E-01 | -2.4503E-01 | 8.37582E-02 | -2.15686E-02 | 2.9964E-02 |
| 6 | -20 | -8.89323E-02 | 7.01936E-04 | 4.74684E-02 | -4.1877E-02 | 1.19403E-02 | -4.6046E-03 |
| 7 | 16.2696 | -8.1513E-02 | 2.122E-02 | -5.02386E-03 | 1.12441E-02 | -2.94916E-03 | 5.57775E-05 |
| 8 | -48.6804 | -7.19781E-02 | 2.8705E-02 | -1.82441E-02 | 9.83787E-04 | 1.26479E-03 | 2.08258E-04 |
| 9 | -3.91946 | -7.15261E-02 | 3.81708E-02 | -1.1265E-02 | 8.51052E-04 | 4.21388E-04 | -6.47436E-05 |
| 10 | -14.011 | -3.56895E-02 | 3.40509E-03 | 1.76919E-03 | -2.07794E-04 | 8.97288E-06 | -2.16751E-06 |
| 11 | -15.6266 | -4.00646E-02 | 5.48056E-03 | -8.33428E-04 | 2.44574E-05 | 6.16287E-06 | 2.93007E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.99 | mm | 0.0559 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -38.91 | mm | 0.311 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.33 | mm | 0.0106 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
