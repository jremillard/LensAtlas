# Camera lens, 6 elements, 12.61 mm, f/2.88

- lens: US12372752B2/example-3
- source: US12372752B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.61
- f_number: 2.88
- half_field_deg: 32.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 6 elements and 6 aspheric surfaces. The focal length is 12.61 mm at f/2.88,
with a half field of 32.03 degrees.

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
- Half field: 32.03 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.861 | 1 | 1.72916 / 54.7 | element 1 |
| 2 | 8.926 | 1.09 | air |  |
| 3 | infinity | 0.55 | air | stop |
| 4 | 7.814 | 0.81 | 2.001 / 29.1 | element 2 |
| 5 | -255.281 | 0.1 | air |  |
| 6 | -61.921 | 0.4 | 1.92286 / 20.9 | element 3 |
| 7 | 6.728 | 1.52 | air |  |
| 8 | -10.405 | 0.8 | 1.6804 / 18.1 | element 4, asphere |
| 9 | -18.578 | 0.69 | air | asphere |
| 10 | -7.505 | 1.28 | 1.6356 / 23.9 | element 5, asphere |
| 11 | -5.889 | 0.12 | air | asphere |
| 12 | 7.492 | 1.9 | 1.5439 / 56 | element 6, asphere |
| 13 | 7.255 | 4.187313 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | -1.16579E-02 | 9.234E-04 | -1.96407E-04 | 3.26667E-05 | -5.02605E-06 | 0 |
| 9 | 0 | -1.19318E-02 | 7.01526E-04 | 7.06491E-05 | -1.24604E-05 | 5.15017E-07 | 0 |
| 10 | 0 | -2.01834E-04 | -1.54371E-04 | 3.25581E-05 | -1.09711E-06 | -2.61832E-09 | 0 |
| 11 | 0 | 1.50168E-03 | -3.40868E-05 | -1.74033E-05 | 1.74869E-06 | -4.27577E-08 | 0 |
| 12 | 0 | -6.28654E-03 | 7.04829E-05 | 1.06047E-05 | -5.31978E-07 | 9.95925E-09 | -6.85704E-11 |
| 13 | 0 | -6.57786E-03 | 2.21104E-04 | -7.14307E-06 | 1.69631E-07 | -2.34045E-09 | 1.30153E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.61 | mm | 0.0504 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.262 | mm | 0.106 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.586 | mm | 0.0607 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.558 | mm | 0.0525 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.193 | mm | 0.0168 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.03 deg | 7.89 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
