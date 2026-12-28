# Zoom lens, 6 elements, 5.199 to 19.27 mm, f/3.16 to 6.79

- lens: US9086579B2/embodiment-7
- source: US9086579B2
- example: Embodiment 7, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.199 to 19.27
- f_number: 3.16 to 6.79
- half_field_deg: 37.41 to 11.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 6 elements and 5 aspheric surfaces. The focal length is
5.199 to 19.27 mm at f/3.16 to 6.79, with a half field of 37.41 to 11.56 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1986 | 3.16472 | 37.4101 | 11.5554 | 3.6829 | 2.8857 | 0.412454 |
| 2 | 9.9948 | 4.41652 | 21.5821 | 4.3796 | 8.2387 | 2.7113 | 0.391891 |
| 3 | 19.2696 | 6.78785 | 11.5618 | 0.5 | 16.5344 | 2.8213 | 0.373358 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.7161 | 0.3 | 1.72916 / 54.7 | element 1 |
| 2 | 5.0969 | 1.3716 | air |  |
| 3 | 7.316 | 1.4811 | 1.6069 / 27 | element 2, asphere |
| 4 | 16.0814 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.1954 | 1.6905 | 1.72916 / 54.7 | element 3 |
| 7 | -5.9966 | 0.4 | 1.62004 / 36.3 | element 4 |
| 8 | 13.5998 | 0.4897 | air |  |
| 9 | 7.3609 | 0.9577 | 1.6069 / 27 | element 5, asphere |
| 10 | 3.7745 | d10 | air |  |
| 11 | 147.8988 | 1.6864 | 1.52996 / 55.8 | element 6, asphere |
| 12 | -10.1567 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.42338E-04 | 4.38191E-05 | -9.30563E-06 | 7.86242E-07 | -4.15479E-08 | 8.76075E-10 | 6.2141E-12 |
| 4 | 0 | -4.61356E-04 | 4.81903E-06 | -3.02859E-06 | -3.22742E-08 | 6.22407E-09 | 0 | 0 |
| 9 | 0 | -4.86221E-03 | 7.27221E-05 | -2.92714E-04 | 7.11677E-05 | -6.0983E-06 | 0 | 0 |
| 11 | 0 | 6.20292E-05 | 4.59789E-05 | -3.57498E-07 | -1.90404E-07 | 6.34574E-09 | 0 | 0 |
| 12 | 0 | 7.00267E-04 | -3.95506E-05 | 8.15756E-06 | -6.00854E-07 | 1.35389E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1986 | mm | 0.0208 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.41253 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.4101 deg, position 1 | 3.485 | mm | 0.0697 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 9.9948 | mm | 0.04 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.39187 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 19.2696 | mm | 0.0771 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37334 | mm | 0.00963 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
