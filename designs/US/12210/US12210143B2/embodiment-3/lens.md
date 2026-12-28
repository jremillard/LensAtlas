# Zoom lens, 5 elements, 10.6 to 15.86 mm, f/2.84 to 4.32

- lens: US12210143B2/embodiment-3
- source: US12210143B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.6 to 15.86
- f_number: 2.84 to 4.32
- half_field_deg: 13.7 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by LARGAN PRECISION CO., LTD. from the patent "Image system lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 10.6 to 15.86 mm at f/2.84 to 4.32, with a half field of 13.7 to 8.9 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 |
|---|---|---|---|---|---|---|
| 1 | 10.6 | 2.84 | 13.7 | 5.022 | 2.705 | 1.062 |
| 2 | 15.86 | 4.32 | 8.9 | 1.129 | 0.481 | 7.179 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.328 | air |  |
| 2 | 5.4726 | 1.36 | 1.545 / 56.1 | element 1, asphere |
| 3 | 13.228 | 0.261 | air | asphere |
| 4 | 6.972 | 0.6 | 1.614 / 25.6 | element 2, asphere |
| 5 | 3.8078 | d5 | air | asphere |
| 6 | infinity | -0.185 | air | stop |
| 7 | 5.9521 | 2.47 | 1.693 / 53.2 | element 3, asphere |
| 8 | -18.0815 | d8 | air | asphere |
| 9 | -5.6644 | 1 | 1.686 / 18.4 | element 4, asphere |
| 10 | -5.9841 | 0.051 | air | asphere |
| 11 | -13.6111 | 1.207 | 1.534 / 56 | element 5, asphere |
| 12 | 7.7798 | 0.153 | air | asphere |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.77577 | 1.16524E-03 | -6.97864E-04 | 9.74582E-05 | -2.48869E-05 | 3.42547E-06 | -2.19563E-07 | 5.33303E-09 |
| 3 | -3.58505 | 1.14034E-02 | -6.78852E-03 | 1.20416E-03 | -1.13669E-04 | 5.27997E-06 | -3.04526E-08 | -7.51335E-09 |
| 4 | 3.4116 | 2.33373E-02 | -9.01733E-03 | 1.67786E-03 | -2.41445E-04 | 3.45804E-05 | -4.22709E-06 | 3.06914E-07 |
| 5 | -0.128846 | 1.38006E-02 | -3.65302E-03 | 2.83652E-04 | 5.77154E-05 | -2.11394E-05 | 2.4414E-06 | -1.07309E-07 |
| 7 | 0.418904 | 2.22691E-04 | 3.5561E-05 | -6.99107E-06 | 2.5005E-07 | 0 | 0 | 0 |
| 8 | -27.3938 | 1.18643E-03 | 7.45689E-05 | -6.26383E-07 | -9.66805E-07 | 0 | 0 | 0 |
| 9 | 0 | 1.50881E-02 | -1.04853E-03 | 2.7388E-04 | -7.18655E-05 | 6.3767E-06 | 1.12529E-07 | 0 |
| 10 | 0 | 2.5967E-02 | -1.29291E-02 | 1.13149E-02 | -5.67633E-03 | 1.53243E-03 | -1.61495E-04 | 0 |
| 11 | 0 | 7.28252E-03 | -1.52632E-02 | 1.43161E-02 | -7.31252E-03 | 2.00107E-03 | -2.15209E-04 | 7.15225E-07 |
| 12 | -17.7034 | -5.86206E-03 | 9.65457E-04 | -3.47746E-04 | 1.50767E-04 | -4.81118E-05 | 9.86387E-06 | -8.86177E-07 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 2.30977E-10 |
| 4 | -9.36972E-09 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.6 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16.13 | mm | 0.129 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.72 | mm | 0.118 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.74 | mm | 0.0539 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 566.5 | mm | 4.53 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.09 | mm | 0.0727 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 15.86 | mm | 0.0634 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- Zoom lens; the states with the object at infinity are given.
