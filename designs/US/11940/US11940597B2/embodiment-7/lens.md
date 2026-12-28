# Telephoto lens, 5 elements, 23.09 mm, f/4.2

- lens: US11940597B2/embodiment-7
- source: US11940597B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.09
- f_number: 4.2
- half_field_deg: 8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens system,
imaging apparatus and electronic device". It has 5 elements and 8 aspheric surfaces. The focal
length is 23.09 mm at f/4.2, with a half field of 8 degrees.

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
- Half field: 8.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.129 | 8 | 1.534 / 56 | element 1 |
| 2 | infinity | 0.2 | air |  |
| 3 | 19.411 | 1.671 | 1.534 / 56 | element 2, asphere |
| 4 | -15.15 | 0.05 | air | asphere |
| 5 | -28.667 | 0.827 | 1.634 / 23.8 | element 3, asphere |
| 6 | 14.096 | 0.184 | air | asphere |
| 7 | infinity | 8.392 | air | stop |
| 8 | 10.843 | 2.222 | 1.678 / 17.6 | element 4, asphere |
| 9 | 79.914 | 3.637 | air | asphere |
| 10 | -58.507 | 0.619 | 1.704 / 14 | element 5, asphere |
| 11 | 9.588 | 3 | air | asphere |
| 12 | infinity | 0.21 | 1.516 / 64.2 |  |
| 13 | infinity | 0.555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.8524 | -1.7842E-05 | 2.156E-07 | -1.4869E-05 | 4.6001E-06 | -7.3799E-07 | 5.9198E-08 | -1.9946E-09 |
| 4 | 0 | 1.1673E-03 | -8.3078E-04 | 2.1616E-04 | -8.2765E-06 | -5.5607E-06 | 8.9193E-07 | -4.1872E-08 |
| 5 | 0 | -1.4985E-03 | -5.4902E-04 | 2.2378E-04 | -2.0336E-05 | -2.7154E-06 | 5.7089E-07 | -2.665E-08 |
| 6 | -43.351 | -9.1057E-04 | -4.1964E-05 | 7.0557E-05 | -2.2061E-05 | 4.2236E-06 | -4.9909E-07 | 2.6751E-08 |
| 8 | 0 | -5.2375E-04 | 1.3809E-05 | -1.1965E-06 | -1.2228E-07 | 3.9502E-08 | -3.3605E-09 | 9.1404E-11 |
| 9 | 0 | -9.5231E-04 | 3.6623E-05 | -2.6363E-06 | -2.7991E-07 | 8.6377E-08 | -7.3717E-09 | 2.0717E-10 |
| 10 | 0 | -1.3183E-02 | 1.4673E-03 | -1.1231E-04 | 6.2188E-07 | 9.2207E-07 | -8.6284E-08 | 2.508E-09 |
| 11 | 0 | -1.3049E-02 | 1.7879E-03 | -2.0272E-04 | 1.656E-05 | -8.5939E-07 | 2.4059E-08 | -2.747E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.09 | mm | 0.0924 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 32.06 | mm | 0.256 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.2 | mm | 0.13 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.79 | mm | 0.118 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.27 | mm | 0.146 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.66 | mm | 0.0933 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
