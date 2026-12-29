# Camera lens, 5 elements, 5.12 mm, f/2.8

- lens: US6545714B1/example-1
- source: US6545714B1
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.12
- f_number: 2.8
- half_field_deg: 31.68
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Image pickup apparatus". It has 5
elements and one aspheric surface. The focal length is 5.12 mm at f/2.8, with a half field of 31.68
degrees.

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
- Half field: 31.685 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.2689 | 2.3 | 1.84666 / 23.78 | element 1 |
| 2 | 53.6681 | 0.25 | air |  |
| 3 | 5.0828 | 0.75 | 1.48749 / 70.2 | element 2 |
| 4 | 1.9499 | 1.7661 | air |  |
| 5 | infinity | 1.1 | air | stop |
| 6 | -8.4429 | 0.8 | 1.84666 / 23.78 | element 3 |
| 7 | 9.502 | 3.5 | 1.72916 / 54.68 | element 4 |
| 8 | -4.4294 | 0.15 | air |  |
| 9 | 9.0885 | 3.6 | 1.60311 / 60.68 | element 5 |
| 10 | -18.2764 | 1.5 | air | asphere |
| 11 | infinity | 0.75 | 1.48749 / 70.2 |  |
| 12 | infinity | 3.911852 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 0 | 7.337E-04 | -6.5295E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.12 | mm | 0.0205 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.9118 | mm | 0.0156 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
