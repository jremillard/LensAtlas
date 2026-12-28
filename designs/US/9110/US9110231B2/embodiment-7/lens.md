# Camera lens, 9 elements, 1 mm, f/2.09

- lens: US9110231B2/embodiment-7
- source: US9110231B2
- example: Embodiment 7, TABLE-US-00025 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.09
- half_field_deg: 42.82
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 mm at f/2.09, with a half field of 42.82 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.8216 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.26 | 0.0601 | 1.88202 / 37.2 | element 1 |
| 2 | 0.5911 | 0.3949 | air | asphere |
| 3 | -44.4379 | 0.0515 | 1.48749 / 70.4 | element 2 |
| 4 | 1.4183 | 0.2205 | air |  |
| 5 | 1.3804 | 0.1392 | 2.001 / 29.1 | element 3 |
| 6 | -4.5139 | 0.0682 | air |  |
| 7 | -1.5268 | 0.0515 | 1.80518 / 25.5 | element 4 |
| 8 | -8.1945 | 0.1462 | 1.60311 / 60.7 | element 5 |
| 9 | -1.084 | 0.1887 | air |  |
| 10 | infinity | 0.3046 | air | stop |
| 11 | -1.305 | 0.0473 | 1.82115 / 24.1 | element 6, asphere |
| 12 | 9.8648 | 0.0829 | air |  |
| 13 | -2.2619 | 0.1378 | 1.6968 / 55.5 | element 7 |
| 14 | -0.8206 | 0.0043 | air |  |
| 15 | -6.5333 | 0.2913 | 1.6968 / 55.5 | element 8 |
| 16 | -0.7599 | 0.0787 | air |  |
| 17 | -5.8548 | 0.0515 | 2.00069 / 25.5 | element 9 |
| 18 | 5.1312 | 1.417401 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -6.96803E-02 | 1.06733E-01 | -2.79321E+00 | 1.09438E+01 | -2.32036E+01 |
| 11 | 0 | -1.19748E+00 | 6.56409E-01 | -3.20657E+01 | 1.69965E+02 | -5.87842E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0001 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.41738 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.8216 deg | 0.859 | mm | 0.0172 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
