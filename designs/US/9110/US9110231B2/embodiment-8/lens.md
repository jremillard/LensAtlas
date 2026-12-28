# Camera lens, 9 elements, 1 mm, f/2.71

- lens: US9110231B2/embodiment-8
- source: US9110231B2
- example: Embodiment 8, TABLE-US-00029 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.71
- half_field_deg: 43.72
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner focus
lens system, interchangeable lens apparatus and camera system". It has 9 elements and 3 aspheric
surfaces. The focal length is 1 mm at f/2.71, with a half field of 43.72 degrees.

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
- Half field: 43.724 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0009 | 0.0515 | 1.525 / 70.3 | element 1 |
| 2 | 0.4142 | 0.23 | air | asphere |
| 3 | -1.363 | 0.0344 | 1.69895 / 30 | element 2 |
| 4 | -3.9579 | 0.0043 | air |  |
| 5 | 0.9411 | 0.088 | 1.8042 / 46.5 | element 3 |
| 6 | -2.6809 | 0.0644 | air |  |
| 7 | infinity | 0.1074 | air | stop |
| 8 | -2.0351 | 0.0429 | 1.68893 / 31.1 | element 4, asphere |
| 9 | 0.3827 | 0.2197 | 1.91082 / 35.2 | element 5 |
| 10 | -1.2206 | 0.1797 | air |  |
| 11 | -0.7253 | 0.0472 | 2.00178 / 19.3 | element 6, asphere |
| 12 | -11.0321 | 0.0043 | air |  |
| 13 | 19.1133 | 0.0833 | 1.8042 / 46.5 | element 7 |
| 14 | -1.9278 | 0.1523 | air |  |
| 15 | 10.0227 | 0.2461 | 2.001 / 29.1 | element 8 |
| 16 | -1.1065 | 0.0889 | air |  |
| 17 | -1.0925 | 0.0515 | 1.69895 / 30 | element 9 |
| 18 | -7.0575 | 0.492025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.45151E-02 | 2.45062E+01 | -4.60967E+02 | 4.77007E+03 | -1.48213E+04 |
| 8 | 0 | 2.73912E-01 | 7.42251E+00 | -2.3629E+02 | 3.56354E+03 | -2.46044E+04 |
| 11 | 0 | -1.99685E+00 | 8.49723E+00 | -6.37756E+02 | 8.78338E+03 | -5.93783E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9998 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.49203 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.724 deg | 0.859 | mm | 0.0172 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
