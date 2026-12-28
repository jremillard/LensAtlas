# Camera lens, 11 elements, 1 mm, f/1.46

- lens: US9110231B2/embodiment-6
- source: US9110231B2
- example: Embodiment 6, TABLE-US-00021 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.46
- half_field_deg: 43.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 11 elements and 3 aspheric
surfaces. The focal length is 1 mm at f/1.46, with a half field of 43.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.1737 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2486 | 0.0601 | 1.58913 / 61.3 | element 1 |
| 2 | 0.7487 | 0.7286 | air |  |
| 3 | -2.7607 | 0.0515 | 1.64769 / 33.8 | element 2 |
| 4 | 2.5187 | 0.2194 | 2.001 / 29.1 | element 3 |
| 5 | -2.1962 | 0.0217 | air |  |
| 6 | -1.7847 | 0.0515 | 1.58144 / 40.9 | element 4 |
| 7 | 3.7051 | 0.0594 | air |  |
| 8 | 1.1232 | 0.257 | 1.91082 / 35.2 | element 5 |
| 9 | -1.8513 | 0.0344 | 1.78472 / 25.7 | element 6 |
| 10 | 0.7227 | 0.2085 | 1.816 / 46.7 | element 7 |
| 11 | -13.9699 | 0.0644 | air |  |
| 12 | infinity | 0.2987 | air | stop |
| 13 | -2.5038 | 0.0387 | 2.00178 / 19.3 | element 8, asphere |
| 14 | -9.0871 | 0.0319 | air |  |
| 15 | -42.2874 | 0.4347 | 1.91082 / 35.2 | element 9 |
| 16 | -0.7908 | 0.0445 | air |  |
| 17 | -1.1751 | 0.4174 | 1.54814 / 45.8 | element 10 |
| 18 | -0.9089 | 0.1132 | air |  |
| 19 | -0.6965 | 0.043 | 2.00178 / 19.3 | element 11, asphere |
| 20 | -4.2365 | 0.172937 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -8.73195E-01 | -7.86743E-01 | -6.38964E+00 | -9.61505E+00 | 1.00121E+01 |
| 19 | -0.464708 | -8.89109E-01 | 5.61149E+00 | -1.1794E+01 | 6.81379E+00 | -2.12358E-01 |
| 20 | 25.7249 | -9.92009E-01 | 3.12457E+00 | -4.90657E+00 | 1.32791E+00 | 1.74827E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0002 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17291 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.1737 deg | 0.859 | mm | 0.0172 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
