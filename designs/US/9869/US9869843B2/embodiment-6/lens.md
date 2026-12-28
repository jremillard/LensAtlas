# Miniature camera lens, 4 elements, 2.907 mm, f/1.8

- lens: US9869843B2/embodiment-6
- source: US9869843B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.907
- f_number: 1.8
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.907 mm at
f/1.8, with a half field of 37.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8027 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.476081 | 0.676 | 1.544 / 56.09 | element 1, asphere |
| 3 | 9.13957 | 0.211 | air | asphere |
| 4 | 5.686718 | 0.218 | 1.642 / 22.46 | element 2, asphere |
| 5 | 2.569368 | 0.329 | air | asphere |
| 6 | -2.47272 | 0.676 | 1.544 / 56.09 | element 3, asphere |
| 7 | -0.922975 | 0.027 | air | asphere |
| 8 | 1.790752 | 0.498 | 1.544 / 56.09 | element 4, asphere |
| 9 | 0.765584 | 0.316 | air | asphere |
| 10 | infinity | 0.22 | 1.517 / 64.13 |  |
| 11 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.294344 | 1.285533E-01 | 2.220165E-02 | -3.977141E-01 | 6.628288E-01 | -5.166019E-01 | 0 | 0 |
| 3 | 0 | -1.748593E-01 | -1.900763E-01 | 2.167525E-01 | -1.574956E-01 | 2.47494E-02 | 0 | 0 |
| 4 | 0 | -3.502257E-01 | -6.712673E-01 | 1.442109E+00 | -9.768362E-02 | -1.21371E+00 | 7.411765E-01 | 0 |
| 5 | 4.201548 | -1.663531E-01 | -4.507822E-01 | 9.131616E-01 | 2.02371E-01 | -1.26638E+00 | 7.475206E-01 | 0 |
| 6 | 0 | 2.600929E-01 | -6.138616E-01 | 1.049916E+00 | -1.684801E+00 | 1.840371E+00 | -8.459899E-01 | 0 |
| 7 | -1.653491 | 3.106971E-02 | 1.15789E-01 | -5.261652E-01 | 1.082951E+00 | -1.555155E+00 | 1.580186E+00 | -9.172569E-01 |
| 8 | 0 | -5.852337E-01 | 7.580762E-01 | -8.940737E-01 | 7.461471E-01 | -3.918453E-01 | 1.219895E-01 | -2.050533E-02 |
| 9 | -3.972093136 | -3.205328E-01 | 4.478389E-01 | -4.81986E-01 | 3.523756E-01 | -1.728184E-01 | 5.601946E-02 | -1.152475E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 2.442477E-01 | -1.872982E-02 |
| 8 | 1.41758E-03 | 0 |
| 9 | 1.364196E-03 | -7.087098E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.907 | mm | 0.0116 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.128 | mm | 0.025 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.442 | mm | 0.0595 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.338 | mm | 0.0187 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.957 | mm | 0.0237 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -7.50598): patent's element focal length is at the 555
  nm reference; the printed index 1.642 is the d-line value (~0.8% off).
