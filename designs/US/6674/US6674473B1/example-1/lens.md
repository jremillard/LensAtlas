# Camera lens, 5 elements, 9.4 mm, f/2.8

- lens: US6674473B1/example-1
- source: US6674473B1
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.4
- f_number: 2.8
- half_field_deg: 31.16
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Image pickup apparatus". It has 5
elements and one aspheric surface. The focal length is 9.4 mm at f/2.8, with a half field of 31.16
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.2904 | 7.1301 | 1.85504 / 23.78 | element 1 |
| 2 | 31.5332 | 0.25 | air |  |
| 3 | 9.5862 | 1.2 | 1.48915 / 70.23 | element 2 |
| 4 | 3.3172 | 3.6931 | air |  |
| 5 | infinity | 1.2117 | air | stop |
| 6 | -7.4389 | 1.2 | 1.85504 / 23.78 | element 3 |
| 7 | 285.9688 | 2.2502 | 1.73234 / 54.68 | element 4 |
| 8 | -5.8435 | 0.15 | air |  |
| 9 | 11.4711 | 12.8153 | 1.60548 / 60.64 | element 5 |
| 10 | -13.4741 | 2.75 | air | asphere |
| 11 | infinity | 1 | 1.48915 / 70.23 |  |
| 12 | infinity | 3.820889 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 3.56156E-04 | 3.16853E-09 | 4.61305E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.821 | mm | 0.0153 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
