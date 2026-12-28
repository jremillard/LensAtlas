# Camera lens, 11 elements, 48.253 mm, f/1.86

- lens: US12326610B2/example-3
- source: US12326610B2
- example: Example 3, TABLE-US-00015 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.253
- f_number: 1.86
- half_field_deg: 24.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 11 elements and 6 aspheric
surfaces. The focal length is 48.253 mm at f/1.86, with a half field of 24.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1429 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.8033 | 5.545 | 1.85825 / 30.8 | element 1 |
| 2 | 86.3957 | 0.3 | air |  |
| 3 | 46.9296 | 1.2 | 1.497 / 81.6 | element 2 |
| 4 | 18.1398 | 15.5721 | air |  |
| 5 | -25.7805 | 1.2 | 1.63816 / 31.9 | element 3 |
| 6 | 26.6896 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 26.6896 | 7.53 | 1.60063 / 64.4 | element 5 |
| 8 | -49.6378 | 0.738 | air |  |
| 9 | infinity | 2.87 | air | stop |
| 10 | 40.9347 | 8.4088 | 1.59282 / 68.6 | element 6 |
| 11 | -49.0861 | 0.3 | air |  |
| 12 | 77.8087 | 4.0556 | 1.5157 / 55.8 | element 7, asphere |
| 13 | -148.217 | 1.8 | air | asphere |
| 14 | 51.393 | 2 | 1.51607 / 56.3 | element 8, asphere |
| 15 | 21.9384 | 12.7743 | air | asphere |
| 16 | 1484.4729 | 5.6021 | 1.5157 / 55.8 | element 9, asphere |
| 17 | -39.6408 | 5.6673 | air | asphere |
| 18 | 237.7448 | 2.5823 | 1.81281 / 42.8 | element 10 |
| 19 | -511.5569 | 5.6446 | air |  |
| 20 | -20.6064 | 1.2 | 1.53265 / 55.5 | element 11 |
| 21 | -71.049 | 12.9 | air |  |
| 22 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 8.30117E-06 | 3.7533E-08 | 6.41432E-11 | -2.10862E-13 |
| 13 | 0 | 2.22564E-05 | 5.27589E-08 | 0 | 0 |
| 14 | 0 | 5.65185E-06 | -9.83708E-08 | 2.08923E-10 | 0 |
| 15 | -1.42129 | 2.9672E-05 | -1.28984E-07 | 2.84244E-10 | 0 |
| 16 | 0 | 3.66775E-05 | -1.59762E-08 | -6.65434E-12 | 0 |
| 17 | 0 | 1.83234E-05 | -1.96132E-08 | 4.85705E-11 | -1.88164E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.253 | mm | 0.193 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.1429 deg | 21.3216 | mm | 0.426 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
