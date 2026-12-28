# Miniature camera lens, 6 elements, 5.5 mm, f/2.43

- lens: US10627603B2/embodiment-7
- source: US10627603B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 2.43
- half_field_deg: 22.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 5.5 mm at f/2.43, with a half field of 22.3 degrees.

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
- Half field: 22.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5 | air | stop |
| 2 | 1.489 | 0.465 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.067 | 0.06 | air | asphere |
| 4 | 2.971 | 0.45 | 1.544 / 55.9 | element 2, asphere |
| 5 | 20.802 | 0.135 | air | asphere |
| 6 | 10.658 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | 2.419 | 0.242 | air | asphere |
| 8 | 8.449 | 0.8 | 1.639 / 23.5 | element 4, asphere |
| 9 | 7.754 | 0.735 | air | asphere |
| 10 | -110.405 | 0.534 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.504 | 0.099 | air | asphere |
| 12 | 22.389 | 0.633 | 1.65 / 21.5 | element 6, asphere |
| 13 | -210.47 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19563 | 3.2293E-03 | 4.7964E-03 | 2.2052E-03 | -2.6719E-03 | 1.7893E-03 | 0 | 0 |
| 3 | 0.10768 | 2.4776E-04 | 5.2248E-04 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0.25973 | 1.4843E-03 | -3.9307E-03 | 0 | 0 | 0 | 0 | 0 |
| 5 | 38.491 | -8.101E-02 | 2.1608E-01 | -2.383E-01 | 1.1538E-01 | -1.8965E-03 | -1.644E-02 | 0 |
| 6 | -13.121 | -2.8689E-01 | 9.3265E-01 | -1.2895E+00 | 9.8672E-01 | -3.7945E-01 | 3.0635E-02 | 0 |
| 7 | 0.42886 | -2.8466E-01 | 9.9876E-01 | -1.3318E+00 | 1.2185E+00 | -4.7198E-01 | 0 | 0 |
| 8 | -17.568 | -1.0603E-01 | 9.3315E-02 | 2.4821E-01 | -5.9227E-01 | 6.3319E-01 | -2.5402E-01 | 0 |
| 9 | 43.492 | -5.1956E-02 | 3.4678E-02 | 5.1867E-02 | -1.0436E-01 | 1.144E-01 | -5.1651E-02 | 0 |
| 10 | 66 | -1.6745E-01 | -3.599E-02 | 6.0269E-02 | -1.8115E-02 | 7.506E-03 | 3.0872E-03 | -2.8765E-03 |
| 11 | 1.2641 | -1.3816E-01 | 4.0642E-03 | 4.0839E-02 | -3.0003E-02 | 1.0118E-02 | -1.623E-03 | 7.9074E-05 |
| 12 | 90 | -6.6488E-02 | 2.6618E-02 | 4.439E-02 | -6.396E-02 | 3.3717E-02 | -8.4416E-03 | 8.1133E-04 |
| 13 | 86.951 | -7.1296E-02 | 2.8821E-02 | 8.1632E-03 | -1.2712E-02 | 4.8191E-03 | -8.423E-04 | 5.7264E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.82 | mm | 0.0386 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.31 | mm | 0.0505 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -267.13 | mm | 2.14 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.23 | mm | 0.0498 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 31.15 | mm | 0.249 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
