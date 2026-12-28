# Camera lens, 14 elements, 35.42 mm, f/1.45

- lens: US9417436B2/example-2
- source: US9417436B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.42
- f_number: 1.45
- half_field_deg: 31.42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 35.42 mm at
f/1.45, with a half field of 31.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.42 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.56 | 3.67 | 1.58313 / 59.4 | element 1 |
| 2 | 25.389 | 13.24 | air | asphere |
| 3 | -177.398 | 1.93 | 1.48749 / 70.2 | element 2 |
| 4 | 42.723 | 2.83 | air |  |
| 5 | 78.61 | 6.08 | 1.91082 / 35.3 | element 3 |
| 6 | -126.409 | 4.36 | air |  |
| 7 | -45.423 | 1.84 | 1.53172 / 48.8 | element 4 |
| 8 | 97.064 | 2.21 | air |  |
| 9 | 75.538 | 6.05 | 1.497 / 81.5 | element 5 |
| 10 | -101.033 | 1.2 | 1.80518 / 25.4 | element 6 |
| 11 | 588.889 | 0.2 | air |  |
| 12 | 88.937 | 7.1 | 1.72916 / 54.7 | element 7 |
| 13 | -58.874 | 7.69 | air |  |
| 14 | 46.182 | 5.32 | 1.91082 / 35.3 | element 8 |
| 15 | -4754.766 | 0.96 | air |  |
| 16 | 200.189 | 4.85 | 1.497 / 81.5 | element 9 |
| 17 | -65.143 | 1.56 | 1.65412 / 39.7 | element 10 |
| 18 | 30.864 | 5.83 | air |  |
| 19 | infinity | 6.96 | air | stop |
| 20 | -21.936 | 1.5 | 1.80518 / 25.4 | element 11 |
| 21 | -132.55 | 3.2 | 1.72916 / 54.7 | element 12 |
| 22 | -81.634 | 0.33 | air |  |
| 23 | 83.033 | 7.37 | 1.59522 / 67.7 | element 13 |
| 24 | -33.741 | 0.15 | air |  |
| 25 | -139.898 | 4.36 | 1.854 / 40.4 | element 14, asphere |
| 26 | -41.017 | 38.998267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.08011E-06 | -5.77575E-09 | 9.49534E-12 | -1.96264E-14 | 5.7798E-18 |
| 25 | 0 | -7.38078E-06 | -2.8213E-09 | 6.15573E-12 | -3.38342E-14 | 3.92626E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.42 | mm | 0.142 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.42 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
