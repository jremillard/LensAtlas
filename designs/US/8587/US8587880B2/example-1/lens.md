# Camera lens, 8 elements, 23.72 mm, f/2.06

- lens: US8587880B2/example-1
- source: US8587880B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.72
- f_number: 2.06
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Small-size wide angle lens and camera
including the lens". It has 8 elements and 2 aspheric surfaces. The focal length is 23.72 mm at
f/2.06, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.787 | 0.91 | 1.74077 / 27.8 | element 1 |
| 2 | 10.216 | 3.07 | 1.883 / 40.8 | element 2 |
| 3 | 85.567 | 0.9 | air |  |
| 4 | infinity | 5.01 | air | stop |
| 5 | -15.211 | 1.7 | 1.883 / 40.8 | element 3 |
| 6 | -11.699 | 0.3 | air |  |
| 7 | -10.059 | 0.91 | 1.5927 / 35.3 | element 4 |
| 8 | 13.211 | 7.36 | 1.883 / 40.8 | element 5 |
| 9 | -18.976 | 0.2 | air |  |
| 10 | 47.945 | 2.5 | 1.56865 / 58.6 | element 6, asphere |
| 11 | 89.234 | 5.13 | air | asphere |
| 12 | -12.593 | 1.1 | 1.80809 / 22.8 | element 7 |
| 13 | -45.06 | 0.2 | air |  |
| 14 | 46.628 | 3.08 | 1.883 / 40.8 | element 8 |
| 15 | infinity | 2.8 | air |  |
| 16 | infinity | 2.33 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.19022 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1 | 1.359265E-04 | 3.7162356E-06 | -6.5383916E-05 | 1.2224508E-05 | -6.7024023E-07 | -7.0851318E-08 | -1.4834043E-09 |
| 11 | -1 | -3.6381176E-04 | 1.5137686E-03 | -1.4708597E-03 | 6.8718645E-04 | -1.7619011E-04 | 2.2970993E-05 | -1.2455617E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 4.694365E-10 | 7.0944713E-11 | 4.0056802E-12 | -2.5358331E-13 | -6.2786396E-14 | -7.2519329E-15 | -6.2665147E-16 |
| 11 | 1.7608222E-07 | -6.3140576E-08 | 5.2054679E-09 | 6.6772864E-10 | -9.4611209E-11 | -3.2254692E-12 | 5.9858623E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 10 | -1.2454499E-16 | 7.5045399E-18 | 9.487108E-18 | -7.9734604E-19 |
| 11 | 2.3337864E-14 | -1.1788037E-15 | -3.5021994E-16 | 1.8725398E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.72 | mm | 0.0949 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from surface 15, plane plates counted as thickness / index |  | 5.53 | mm | 0.0221 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.0 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants, surface of the back focus.
- BF is measured from surface 15, the flat rear face of the last lens element. The printed K = 0 of
  the aspheric formula corresponds to a conic constant of -1.
