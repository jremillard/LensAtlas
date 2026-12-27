# Camera lens, 12 elements, 10.3 mm, f/3.59

- lens: US9097881B2/example-3
- source: US9097881B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 3.59
- half_field_deg: 39.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus and method
for manufacturing zoom lens system". It has 12 elements and 3 aspheric surfaces. The focal length is
10.3 mm at f/3.59, with a half field of 39.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.88 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.7269 | 1.3 | 1.851348 / 40.1 | element 1 |
| 2 | 9.4719 | 5.75 | air | asphere |
| 3 | 111.484 | 1 | 1.882997 / 40.76 | element 2 |
| 4 | 14.9963 | 1.95 | air |  |
| 5 | 22.259 | 1.9 | 1.84666 / 23.78 | element 3 |
| 6 | 33.3223 | 0.2 | air |  |
| 7 | 18.7069 | 2.1 | 1.80809 / 22.79 | element 4 |
| 8 | 42.8001 | 23.3295 | air |  |
| 9 | 15.0616 | 0.8 | 1.83441 / 37.28 | element 5, asphere |
| 10 | 9.5077 | 2 | 1.729157 / 54.66 | element 6 |
| 11 | 32.9673 | 4.74745 | air |  |
| 12 | infinity | 1.85 | air | stop |
| 13 | 34.6096 | 1.55 | 1.48749 / 70.45 | element 7 |
| 14 | -34.6096 | 1.45 | air |  |
| 15 | 27.0404 | 2 | 1.58313 / 59.38 | element 8 |
| 16 | -17.0002 | 1 | 1.68893 / 31.06 | element 9 |
| 17 | -70.6449 | 1.8 | air |  |
| 18 | -73.1879 | 0.8 | 1.8061 / 40.94 | element 10 |
| 19 | 14.151 | 1.3 | 1.6779 / 55.4 | element 11 |
| 20 | 36.2665 | 1.15 | air |  |
| 21 | -64.5797 | 1.15 | 1.73077 / 40.51 | element 12 |
| 22 | -30.4612 | 18.368386 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.5114 | 1.6354E-05 | 4.5866E-07 | -4.89E-09 | 3.8661E-11 |
| 9 | 0 | -2.17E-05 | -1.55E-07 | 0 | 0 |
| 22 | 3.0626 | 8.2358E-05 | 4.983E-07 | -3.2537E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.37 | mm | 0.0735 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.88 deg | 8.22 | mm | 0.164 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
