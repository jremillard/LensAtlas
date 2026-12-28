# Camera lens, 12 elements, 17.27 mm, f/1.28

- lens: US10191253B2/example-1
- source: US10191253B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.27
- f_number: 1.28
- half_field_deg: 36.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPRATION from the patent "Single focus optical system and optical
apparatus using the same". It has 12 elements and 5 aspheric surfaces. The focal length is 17.27 mm
at f/1.28, with a half field of 36.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.455 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.39 | 1.5 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 18.061 | 3.03 | air |  |
| 3 | 37.369 | 5.62 | 2.00069 / 25.46 | element 2 |
| 4 | -34.405 | 1 | 1.8061 / 40.92 | element 3 |
| 5 | 21.776 | 6.79 | air | asphere |
| 6 | -13.943 | 1.2 | 1.80518 / 25.42 | element 4 |
| 7 | 104.914 | 5.5 | 1.72916 / 54.68 | element 5 |
| 8 | -23.818 | 0.4 | air |  |
| 9 | -51.466 | 3.06 | 2.001 / 29.13 | element 6 |
| 10 | -27.493 | 0.4 | air |  |
| 11 | 456.546 | 3.21 | 1.72916 / 54.68 | element 7 |
| 12 | -54.882 | 0.6 | air |  |
| 13 | infinity | 0.6 | air | stop |
| 14 | 31.746 | 6.64 | 1.43875 / 94.93 | element 8 |
| 15 | -57.403 | 2.6 | air |  |
| 16 | 55.821 | 1.2 | 1.88202 / 37.22 | element 9, asphere |
| 17 | 21.4 | 8.9 | air | asphere |
| 18 | 58.597 | 7.89 | 1.497 / 81.61 | element 10 |
| 19 | -22.104 | 0.4 | air | asphere |
| 20 | 53.129 | 6.95 | 1.6516 / 58.55 | element 11 |
| 21 | -157.363 | 0.4 | air |  |
| 22 | 46.04 | 1.5 | 1.84666 / 23.78 | element 12 |
| 23 | 25 | 13.44 | air |  |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.39089E-05 | -3.51071E-08 | 3.62113E-11 | 0 |
| 5 | 2.001 | 9.68258E-06 | -1.18998E-08 | -7.2454E-10 | 0 |
| 16 | 0 | -2.43484E-05 | 3.04464E-08 | -1.53837E-11 | 0 |
| 17 | 0 | -1.81003E-05 | 8.2351E-09 | -2.70354E-11 | 2.00162E-14 |
| 19 | 0 | 1.70588E-05 | -1.01511E-08 | 4.76074E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.27 | mm | 0.0691 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.455 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
