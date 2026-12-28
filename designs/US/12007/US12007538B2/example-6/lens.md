# Camera lens, 14 elements, 28 mm, f/1.42

- lens: US12007538B2/example-6
- source: US12007538B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 1.42
- half_field_deg: 37.69
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus, and
image pickup system". It has 14 elements and 5 aspheric surfaces. The focal length is 28 mm at
f/1.42, with a half field of 37.69 degrees.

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
- Half field: 37.69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.989 | 1.8 | 1.95906 / 17.5 | element 1 |
| 2 | 30.006 | 7.4 | air |  |
| 3 | 73.542 | 9 | 1.97859 / 20.6 | element 2 |
| 4 | -290.519 | 1.5 | 1.47106 / 83.9 | element 3 |
| 5 | 24.194 | 14.19 | air |  |
| 6 | -80 | 1.5 | 1.67128 / 57.8 | element 4 |
| 7 | -266.628 | 5 | air |  |
| 8 | 64.626 | 5 | 1.58055 / 31.5 | element 5 |
| 9 | -313.228 | 5 | air |  |
| 10 | -49.719 | 2 | 1.67038 / 26.9 | element 6 |
| 11 | 44.135 | 11.45 | 1.56508 / 67.1 | element 7 |
| 12 | -47.302 | 5 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 38.787 | 12.51 | 1.72714 / 54.8 | element 8, asphere |
| 15 | -74.529 | 0.1 | air |  |
| 16 | 52.873 | 5.98 | 1.95906 / 17.5 | element 9 |
| 17 | -278.535 | 1.5 | 1.69634 / 24.6 | element 10 |
| 18 | 30 | 11.47 | air | asphere |
| 19 | -37.873 | 1.5 | 1.86551 / 23.6 | element 11 |
| 20 | 71.699 | 0.1 | air |  |
| 21 | 50.125 | 6.63 | 1.64778 / 59.4 | element 12, asphere |
| 22 | -27.059 | 2 | air | asphere |
| 23 | -65.534 | 4.9 | 1.46434 / 85.8 | element 13 |
| 24 | -26.751 | 0.1 | air |  |
| 25 | -42.638 | 1.5 | 1.98653 / 22.1 | element 14, asphere |
| 26 | -169.152 | 19.93 | air |  |
| 27 | infinity | 1.6 | 1.51633 / 64.2 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -1.51782E-06 | -2.48754E-09 | -2.86357E-12 | 2.08832E-15 |
| 18 | 0 | 6.93613E-06 | 1.36289E-08 | 3.73232E-11 | 0 |
| 21 | 0 | -6.5883E-06 | 1.57407E-08 | 0 | 0 |
| 22 | 0 | 8.01595E-06 | -8.05336E-09 | 5.03912E-11 | 0 |
| 25 | 0.906819 | -4.80133E-06 | -6.31428E-09 | -2.28939E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.99 | mm | 0.088 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.69 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 20.9122): the printed height is that without distortion.
