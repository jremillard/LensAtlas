# Miniature camera lens, 5 elements, 6.78 mm, f/2.42

- lens: US10890738B2/embodiment-2
- source: US10890738B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.78
- f_number: 2.42
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.78 mm at f/2.42, with a half field of 20 degrees.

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
| 1 | infinity | -0.609 | air | stop |
| 2 | 1.89 | 1.144 | 1.534 / 55.9 | element 1, asphere |
| 3 | -16.818 | 0.137 | air | asphere |
| 4 | 53.769 | 0.327 | 1.614 / 26 | element 2, asphere |
| 5 | 3.181 | 0.364 | air | asphere |
| 6 | infinity | 0.179 | air |  |
| 7 | -16.619 | 0.2 | 1.66 / 20.3 | element 3, asphere |
| 8 | 17.401 | 0.29 | air | asphere |
| 9 | -40.394 | 1.823 | 1.634 / 23.8 | element 4, asphere |
| 10 | -6.987 | 0.743 | air | asphere |
| 11 | 3.075 | 0.3 | 1.529 / 45.4 | element 5, asphere |
| 12 | 1.822 | 0.7 | air | asphere |
| 13 | infinity | 0.145 | 1.517 / 64.2 |  |
| 14 | infinity | 0.648 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.050299 | 4.4518E-04 | 1.4542E-03 | -1.8021E-03 | 1.1795E-03 | -4.0405E-04 | 0 | 0 |
| 3 | 0 | 1.6863E-02 | 1.9606E-03 | -1.2065E-02 | 6.3304E-03 | -9.9155E-04 | 0 | 0 |
| 4 | 90 | 1.7685E-03 | 3.927E-02 | -5.1124E-02 | 2.9712E-02 | -5.9434E-03 | 4.3113E-04 | 0 |
| 5 | -41.855 | 1.4811E-01 | -1.6296E-01 | 2.5555E-01 | -2.1881E-01 | 9.0036E-02 | 0 | 0 |
| 7 | -77.113 | -1.1947E-01 | 2.6445E-01 | -1.9864E-01 | 5.1611E-02 | 3.4658E-03 | 0 | 0 |
| 8 | 0 | -1.2878E-01 | 2.9365E-01 | -1.8088E-01 | 1.7241E-02 | 3.0608E-02 | -1.2188E-02 | 0 |
| 9 | 0 | -5.2626E-02 | 6.4756E-02 | -1.3816E-02 | -1.7852E-02 | 1.8128E-02 | -5.6285E-03 | 0 |
| 10 | -1 | -2.4833E-02 | 1.3125E-02 | -1.4166E-03 | -1.6862E-03 | 9.3811E-04 | -1.4177E-04 | 0 |
| 11 | -3.2399 | -2.2659E-01 | 8.1188E-02 | -3.6242E-03 | -1.0002E-02 | 4.1891E-03 | -6.9205E-04 | 4.1855E-05 |
| 12 | -1.2375 | -2.3911E-01 | 1.1894E-01 | -4.3312E-02 | 1.0798E-02 | -1.7883E-03 | 1.7988E-04 | -8.2941E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.78 | mm | 0.0271 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.25 | mm | 0.026 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.52 | mm | 0.0442 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.84 | mm | 0.103 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.05 | mm | 0.104 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.22 | mm | 0.0738 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
