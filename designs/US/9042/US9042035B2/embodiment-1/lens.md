# Miniature camera lens, 5 elements, 7.501 mm, f/1.87

- lens: US9042035B2/embodiment-1
- source: US9042035B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.501
- f_number: 1.87
- half_field_deg: 33.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.501 mm at
f/1.87, with a half field of 33.29 degrees.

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
- Half field: 33.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.1 | 1.54 | 1.53113 / 55.75 | element 1, asphere |
| 2 | -27.74 | 0 | air | asphere |
| 3 | infinity | 0.451 | air | stop |
| 4 | -6.112 | 0.6 | 1.65055 / 21.53 | element 2, asphere |
| 5 | -150 | 0.596 | air | asphere |
| 6 | 3.342 | 0.83 | 1.53113 / 55.75 | element 3, asphere |
| 7 | 4.864 | 0.825 | air | asphere |
| 8 | -17.773 | 1.4 | 1.53113 / 55.75 | element 4, asphere |
| 9 | -2.22 | 0.578 | air | asphere |
| 10 | -80.323 | 0.6 | 1.53113 / 55.75 | element 5, asphere |
| 11 | 1.988 | 0.58 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.453E-03 | -6.6E-04 | 1.49E-04 | -4.93E-05 | 0 |
| 2 | 0 | -3.742E-03 | -6.4E-04 | -4.103E-04 | 5.289E-05 | 0 |
| 4 | 0 | 5.932E-03 | -8.339E-04 | -5.829E-04 | 1.183E-04 | 0 |
| 5 | 0 | -2.38E-03 | 1.889E-03 | -5.921E-04 | 6.452E-05 | 0 |
| 6 | 0 | -1.77E-02 | 8.48E-04 | -1.08E-04 | -4.34E-06 | 0 |
| 7 | 0 | -2.625E-03 | -2.52E-03 | 3.209E-04 | -3.026E-05 | 0 |
| 8 | 0 | 8.875E-03 | -1.569E-03 | -1.122E-04 | -5.645E-06 | 0 |
| 9 | -6.04 | -8.283E-03 | 3.113E-03 | -7.163E-04 | 4.476E-05 | 0 |
| 10 | 0.000066 | -2.73E-02 | 2.464E-03 | -3.368E-04 | 1.687E-05 | 0 |
| 11 | -6.731 | -1.562E-02 | 1.476E-03 | -1.22E-04 | 4.887E-06 | -7.65E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.501 | mm | 0.03 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.978 | mm | 0.00791 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.29 deg | 4.84 | mm | 0.0968 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 1.99482): printed BF is the table's image distance
  (0.580+0.3/1.5168+1.2=1.978), not the paraxial focus the patent defines.
