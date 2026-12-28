# Camera lens, 4 elements, 3.38 mm, f/2.01

- lens: US10983308B2/example-7
- source: US10983308B2
- example: Numerical Example 7, TABLE-US-00025 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 2.01
- half_field_deg: 36.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging lens
system and camera". It has 4 elements and 2 aspheric surfaces. The focal length is 3.38 mm at
f/2.01, with a half field of 36.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9999 | 1.95 | 1.7725 / 49.5 | element 1 |
| 2 | 1.5584 | 1.45 | air | asphere |
| 3 | infinity | 0.2 | air | stop |
| 4 | -4.5501 | 2 | 1.59282 / 68.7 | element 2 |
| 5 | -2.9057 | 0.1 | air |  |
| 6 | 4.8916 | 1.6 | 1.94595 / 18 | element 3 |
| 7 | 3 | 2.9 | 1.55332 / 71.7 | element 4 |
| 8 | -3.1877 | 3.2484 | air | asphere |
| 9 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 10 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.134662 | 7.86035E-03 | -9.30686E-03 | 6.81086E-03 |
| 8 | -0.69191 | 3.98207E-03 | -4.17633E-05 | -5.17118E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.65 deg | 2.2469 | mm | 0.0449 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
