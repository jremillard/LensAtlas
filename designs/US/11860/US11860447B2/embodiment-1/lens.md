# Camera lens, 5 elements, 10.64 mm, f/2.05

- lens: US11860447B2/embodiment-1
- source: US11860447B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.64
- f_number: 2.05
- half_field_deg: 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
10.64 mm at f/2.05, with a half field of 13.2 degrees.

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
- Half field: 13.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.256 | air | stop |
| 2 | 2.938 | 2.09 | 1.545 / 56.1 | element 1, asphere |
| 3 | -12.898 | 0.087 | air | asphere |
| 4 | 8.97 | 0.334 | 1.686 / 18.4 | element 2, asphere |
| 5 | 3.684 | 2.768 | air | asphere |
| 6 | -8.694 | 0.28 | 1.544 / 56 | element 3, asphere |
| 7 | 5.242 | 0.051 | air | asphere |
| 8 | infinity | 0.579 | air |  |
| 9 | -16.102 | 0.358 | 1.686 / 18.4 | element 4, asphere |
| 10 | -15.248 | 0.6 | air | asphere |
| 11 | -4.027 | 0.935 | 1.705 / 17 | element 5, asphere |
| 12 | -5.152 | 0.331 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.134 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.42839 | -5.4892E-04 | 9.574E-04 | -4.1157E-04 | 8.5576E-05 | -8.0394E-06 | 5.5999E-08 | 1.5148E-08 |
| 3 | 23.682 | -8.0833E-03 | 8.9242E-03 | -3.176E-03 | 6.3057E-04 | -6.8589E-05 | 3.2666E-06 | 0 |
| 4 | -53.976 | -2.2873E-02 | 1.049E-02 | -1.3475E-03 | -2.4192E-04 | 8.9532E-05 | -6.9512E-06 | 0 |
| 5 | -19.569 | 2.3809E-02 | -2.3403E-02 | 1.762E-02 | -7.2074E-03 | 1.6114E-03 | -1.7676E-04 | 6.8738E-06 |
| 6 | 27.782 | -3.2273E-03 | -1.0498E-01 | 1.3486E-01 | -1.1627E-01 | 6.6637E-02 | -2.2785E-02 | 3.4278E-03 |
| 7 | -17.596 | 7.8118E-03 | -2.1292E-02 | -3.6901E-02 | 5.6641E-02 | -3.0065E-02 | 5.5488E-03 | 0 |
| 9 | 47.662 | -1.9944E-01 | 5.2137E-01 | -8.5163E-01 | 7.0334E-01 | -3.1599E-01 | 6.9241E-02 | -3.8294E-03 |
| 10 | 48.552 | -1.7884E-01 | 4.2954E-01 | -6.0271E-01 | 4.6265E-01 | -2.1118E-01 | 5.7774E-02 | -8.7014E-03 |
| 11 | -16.22 | -1.0008E-01 | 1.2025E-01 | -7.8992E-02 | 2.4231E-02 | 2.6471E-04 | -2.5868E-03 | 8.0285E-04 |
| 12 | -3.1122 | -1.3364E-01 | 1.0467E-01 | -5.6273E-02 | 2.0665E-02 | -5.4504E-03 | 1.0747E-03 | -1.5802E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | -5.4761E-04 | 0 |
| 10 | 5.5027E-04 | 0 |
| 11 | -1.0595E-04 | 5.3479E-06 |
| 12 | 1.5228E-05 | -6.7986E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.64 | mm | 0.0426 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.35 | mm | 0.0748 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.97 | mm | 0.0478 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 358.12 | mm | 2.86 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -39.84 | mm | 0.319 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
