# Camera lens, 9 elements, 1 mm, f/2.09

- lens: US9110231B2/embodiment-1
- source: US9110231B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.09
- half_field_deg: 43.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 9 elements and 3 aspheric
surfaces. The focal length is 1 mm at f/2.09, with a half field of 43.73 degrees.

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
- Half field: 43.7315 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4277 | 0.0515 | 1.525 / 70.3 | element 1 |
| 2 | 0.5451 | 0.4915 | air | asphere |
| 3 | -1.6221 | 0.0344 | 1.56732 / 42.8 | element 2 |
| 4 | -19.341 | 0.0043 | air |  |
| 5 | 1.0128 | 0.2255 | 1.8042 / 46.5 | element 3 |
| 6 | -2.8865 | 0.0644 | air |  |
| 7 | infinity | 0.1074 | air | stop |
| 8 | -1.9514 | 0.043 | 1.684 / 31.3 | element 4, asphere |
| 9 | 0.4421 | 0.3165 | 1.91082 / 35.2 | element 5 |
| 10 | -1.7319 | 0.2062 | air |  |
| 11 | -0.7026 | 0.0473 | 2.00178 / 19.3 | element 6, asphere |
| 12 | 71.0473 | 0.1411 | 1.8042 / 46.5 | element 7 |
| 13 | -1.0967 | 0.1495 | air |  |
| 14 | 5.8979 | 0.2577 | 2.00069 / 25.5 | element 8 |
| 15 | -1.3535 | 0.1678 | air |  |
| 16 | -1.1587 | 0.0515 | 1.80518 / 25.5 | element 9 |
| 17 | -3.8054 | 0.471444 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.76459E-04 | 3.09254E-01 | -3.54627E+00 | 1.26107E+01 | 1.74223E+00 |
| 8 | 0 | -2.66915E-01 | 2.45018E+00 | -4.57864E+01 | 3.24551E+02 | -1.16477E+03 |
| 11 | 0 | -1.07541E+00 | 6.37889E+00 | -2.05439E+02 | 1.8208E+03 | -8.1235E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.47144 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.7315 deg | 0.859 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
