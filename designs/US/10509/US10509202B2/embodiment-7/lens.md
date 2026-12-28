# Wide-angle lens, 6 elements, 1.28 mm, f/2.21

- lens: US10509202B2/embodiment-7
- source: US10509202B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.28
- f_number: 2.21
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 1.28 mm at f/2.21, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.296 | 1.009 | 1.517 / 64.2 | element 1 |
| 2 | 3.661 | 0.659 | air |  |
| 3 | 3.034 | 0.376 | 1.544 / 55.9 | element 2, asphere |
| 4 | 0.919 | 0.618 | air | asphere |
| 5 | 1.81 | 0.858 | 1.66 / 20.4 | element 3, asphere |
| 6 | -11.112 | 0.772 | air | asphere |
| 7 | -1.505 | 0.478 | 1.544 / 55.9 | element 4, asphere |
| 8 | -1.332 | 0.108 | air | asphere |
| 9 | 2.473 | 0.452 | 1.639 / 23.5 | element 5, asphere |
| 10 | 3.979 | 0.141 | air | asphere |
| 11 | infinity | 0.61 | air | stop |
| 12 | 5.763 | 1.567 | 1.639 / 23.5 | element 6, asphere |
| 13 | -1.619 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.569 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -33.104 | -2.2879E-03 | 6.6302E-03 | -6.8821E-04 | -3.3723E-04 | 8.9467E-05 | -6.0389E-06 | 0 |
| 4 | -1.5403 | -9.4075E-02 | 4.9064E-02 | -2.2525E-02 | 7.7969E-03 | -1.5247E-03 | 1.1793E-04 | 0 |
| 5 | -3.4597 | 3.2668E-02 | -4.167E-02 | 3.1074E-03 | 7.1009E-03 | -2.0043E-03 | 1.316E-04 | 0 |
| 6 | -7.5463 | 1.2156E-02 | -9.325E-03 | 8.5529E-05 | 3.557E-03 | -6.5129E-04 | 0 | 0 |
| 7 | -0.45139 | 1.1153E-01 | -7.9379E-02 | 6.1826E-02 | -3.1777E-02 | 9.7868E-03 | -1.1953E-03 | 0 |
| 8 | -2.9996 | -1.3037E-02 | -1.0828E-02 | 9.1921E-03 | -2.1094E-03 | -1.4733E-04 | 1.7112E-04 | 0 |
| 9 | -5.5098 | -4.651E-02 | 1.4634E-02 | -1.5646E-03 | 3.5707E-02 | 7.9219E-02 | 1.392E-01 | 0 |
| 10 | -68.051 | -1.184E-01 | 2.8791E-02 | -4.0969E-02 | 2.9694E-01 | 1.0157E+00 | 7.2507E+00 | 0 |
| 12 | -82.722 | -2.0504E-01 | 1.4526E+00 | -7.8172E+00 | 2.1635E+01 | -3.376E+01 | 2.7788E+01 | -9.3789E+00 |
| 13 | -2.0588 | -5.8776E-02 | 2.3778E-01 | -4.6575E-01 | 4.5901E-01 | -2.697E-01 | 8.6744E-02 | -1.1636E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.28 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.36 | mm | 0.0509 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.58 | mm | 0.0206 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.42 | mm | 0.0194 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.8 | mm | 0.0864 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.16 | mm | 0.0733 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
