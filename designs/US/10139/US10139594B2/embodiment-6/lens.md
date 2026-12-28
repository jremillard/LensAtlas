# Miniature camera lens, 4 elements, 8.41 mm, f/2.48

- lens: US10139594B2/embodiment-6
- source: US10139594B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.41
- f_number: 2.48
- half_field_deg: 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 8.41 mm at f/2.48, with a half field of 17.8 degrees.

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
- Half field: 17.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.798 | 1.089 | 1.515 / 56.5 | element 1, asphere |
| 2 | -9.605 | -0.28 | air | asphere |
| 3 | infinity | 0.35 | air | stop |
| 4 | -9.195 | 2.7 | 1.607 / 26.6 | element 2, asphere |
| 5 | 9.753 | 1.182 | air | asphere |
| 6 | 5.445 | 0.466 | 1.66 / 20.4 | element 3, asphere |
| 7 | 5.102 | 0.459 | air | asphere |
| 8 | -2.371 | 0.43 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.505 | 0.958 | air | asphere |
| 10 | infinity | 0.3 | 1.51 / 64.2 |  |
| 11 | infinity | 0.989 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2681 | 5.9041E-04 | 3.0563E-03 | -7.5902E-03 | 5.8148E-03 | -2.6458E-03 | 5.5685E-04 | -4.834E-05 |
| 2 | 7.2575 | -2.7686E-03 | -2.8757E-03 | 5.5663E-04 | -1.2066E-03 | 4.8806E-04 | -6.5615E-05 | 0 |
| 4 | 15.714 | 7.0079E-03 | 2.8595E-04 | 7.2772E-04 | -1.2254E-03 | 6.5938E-04 | -9.0533E-05 | 0 |
| 5 | 26.822 | 6.6675E-03 | 3.353E-03 | 1.1274E-03 | -8.2818E-04 | 4.0842E-04 | 0 | 0 |
| 6 | -2.6338 | -5.5894E-02 | 7.2415E-03 | -7.6254E-03 | 2.133E-03 | -6.8344E-04 | 1.5651E-04 | 0 |
| 7 | 4.2232 | -7.1609E-02 | 1.3664E-02 | -6.147E-03 | 1.2629E-03 | -9.2164E-05 | 4.6431E-06 | 0 |
| 8 | -0.52139 | -2.1907E-02 | 2.9287E-02 | -2.8888E-03 | -1.8073E-03 | 5.906E-04 | -6.0488E-05 | 1.7487E-06 |
| 9 | -0.31495 | -7.9344E-03 | 1.6792E-02 | -4.0898E-03 | 2.6185E-04 | 6.549E-05 | -2.0311E-05 | 2.0687E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.41 | mm | 0.0336 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.34 | mm | 0.0347 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.4 | mm | 0.0592 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -265.69 | mm | 2.13 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.55 | mm | 0.124 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
