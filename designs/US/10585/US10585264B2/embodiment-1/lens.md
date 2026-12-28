# Miniature camera lens, 6 elements, 3.875 mm, f/1.8

- lens: US10585264B2/embodiment-1
- source: US10585264B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.875
- f_number: 1.8
- half_field_deg: 42.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.875 mm at f/1.8, with a half field of
42.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.185 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 3.021 | 0.672 | 1.7093 / 60.54 | 1 in the patent, element 1, asphere |
| 3 | 7.228 | 0.044 | air | 2 in the patent, asphere |
| 4 | 5.492 | 0.618 | 1.5328 / 48.6 | 3 in the patent, element 2, asphere |
| 5 | -12.032 | 0.064 | air | 4 in the patent, asphere |
| 6 | -4.804 | 0.202 | 1.606 / 25.3 | 5 in the patent, element 3, asphere |
| 7 | -2.406 | 0.091 | air | 6 in the patent, asphere |
| 8 | -1.57 | 0.245 | 1.615 / 25.3 | 7 in the patent, element 4, asphere |
| 9 | -8.309 | 0.104 | air | 8 in the patent, asphere |
| 10 | 5.153 | 0.975 | 1.544 / 56.2 | 9 in the patent, element 5, asphere |
| 11 | -1.912 | 0.831 | air | 10 in the patent, asphere |
| 12 | -2.691 | 0.505 | 1.7093 / 47.27 | 11 in the patent, element 6, asphere |
| 13 | 3.465 | 0.362 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.23 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.17257 | -3.0735644E-02 | -5.619301E-03 | -6.19316E-04 | -2.1584533E-02 | 2.8235206E-02 | -1.7705134E-02 | 2.393684E-03 |
| 3 | 29.912 | -1.8690494E-01 | 6.4554534E-02 | -3.1583067E-02 | 8.182361E-03 | -3.11694E-03 | -2.396027E-03 | 6.26802E-04 |
| 4 | 17.145 | -1.9553621E-01 | 4.1397156E-02 | 1.920738E-02 | -2.0556322E-02 | 1.0813342E-02 | -1.1141167E-02 | 9.36446E-04 |
| 5 | -240.45 | -1.0037229E-01 | -1.6883101E-01 | 1.6995155E-01 | -5.0531151E-02 | 3.148577E-03 | -1.22285E-03 | 1.49759E-04 |
| 6 | 9.3005 | -6.5348159E-02 | -1.7338495E-01 | 1.3656368E-01 | 3.645857E-03 | -9.445491E-03 | -3.245156E-03 | 1.040575E-03 |
| 7 | -1.356 | -3.1562267E-02 | -8.3681277E-02 | 8.5526821E-02 | -1.7703001E-02 | 2.475847E-03 | -2.232878E-03 | 2.95524E-04 |
| 8 | -0.17553 | -1.5067661E-02 | 5.7419735E-02 | 2.7151318E-02 | -1.3902684E-02 | -5.427797E-03 | 2.386893E-03 | 1.71E-05 |
| 9 | -70.861 | -7.4331372E-02 | 8.0623933E-02 | -1.6959157E-02 | -5.15856E-04 | 1.093916E-03 | -1.39093E-04 | 2.96E-06 |
| 10 | 8.7989 | -5.7667228E-02 | 2.0940008E-02 | -2.2671119E-02 | 6.470794E-03 | -1.055532E-03 | 1.65E-05 | 1.11783E-04 |
| 11 | -0.032037 | 9.8077175E-02 | -3.0873507E-02 | 2.409263E-03 | -1.26E-05 | -2.0814E-04 | 1.05174E-04 | 2.94E-05 |
| 12 | -0.0034893 | 2.9500726E-02 | -5.5262142E-02 | 2.4238434E-02 | -7.306756E-03 | 9.38939E-04 | 1.56846E-04 | -3.62E-05 |
| 13 | -0.73125 | -4.805778E-02 | 6.555123E-03 | -4.31115E-04 | -4.38E-05 | 1.14E-05 | -7.94E-07 | 1.54E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.875 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.185 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.60162): the printed height is that without distortion.
