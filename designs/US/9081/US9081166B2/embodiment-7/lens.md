# Camera lens, 11 elements, 1 mm, f/1.24

- lens: US9081166B2/embodiment-7
- source: US9081166B2
- example: Embodiment 7, TABLE-US-00026 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.24
- half_field_deg: 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 11 elements and 3 aspheric
surfaces. The focal length is 1 mm at f/1.24, with a half field of 14.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.4014 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9369 | 0.1314 | 1.8042 / 46.5 | element 1 |
| 2 | -12.1941 | 0.0217 | air |  |
| 3 | 4.069 | 0.0261 | 1.5927 / 35.4 | element 2 |
| 4 | 1.5139 | 0.0725 | air |  |
| 5 | -4.7753 | 0.0261 | 1.6727 / 32.2 | element 3 |
| 6 | 0.5213 | 0.156 | 1.80139 / 45.4 | element 4 |
| 7 | -22.4195 | 0.0239 | air | asphere |
| 8 | infinity | 0.0456 | air | stop |
| 9 | -4.3074 | 0.0261 | 1.48749 / 70.4 | element 5 |
| 10 | 0.6309 | 0.2434 | air |  |
| 11 | 0.723 | 0.0962 | 1.58913 / 61.3 | element 6, asphere |
| 12 | -4.5629 | 0.0435 | air | asphere |
| 13 | -2.4077 | 0.0261 | 1.69895 / 30 | element 7 |
| 14 | 0.658 | 0.095 | air |  |
| 15 | -188.7289 | 0.0569 | 2.001 / 29.1 | element 8 |
| 16 | -1.065 | 0.0043 | air |  |
| 17 | 0.9587 | 0.1364 | 2.001 / 29.1 | element 9 |
| 18 | -0.5568 | 0.0261 | 1.76182 / 26.6 | element 10 |
| 19 | 0.337 | 0.0933 | 1.8042 / 46.5 | element 11 |
| 20 | 0.7591 | 0.388373 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 4.66046E-01 | -7.5628E-01 | 2.19401E+00 | 0 |
| 11 | 0 | 3.78057E-01 | -5.34753E-01 | 0 | 0 |
| 12 | 0 | 8.69077E-01 | -1.13311E+00 | 5.25258E+00 | -3.60363E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0002 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.38837 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
