# Wide-angle lens, 18 elements, 7.14 mm, f/2.88

- lens: US9958656B2/example-22
- source: US9958656B2
- example: Example 22, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.14
- f_number: 2.88
- half_field_deg: 57.37
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 18 elements and 5 aspheric surfaces. The focal length is 7.14 mm at f/2.88, with a
half field of 57.37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.365 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37 | 2.7 | 1.72916 / 54.68 | element 1 |
| 2 | 23 | 5.82 | air |  |
| 3 | 18.616 | 3 | 1.6935 / 53.18 | element 2, asphere |
| 4 | 8.735 | 7.34 | air | asphere |
| 5 | 25.165 | 1.5 | 1.83481 / 42.73 | element 3 |
| 6 | 13.5 | 8.18 | air |  |
| 7 | -33.282 | 1.15 | 1.437 / 95.1 | element 4 |
| 8 | 38.702 | 0.15 | air |  |
| 9 | 28.445 | 4.13 | 1.883 / 40.76 | element 5 |
| 10 | -197.232 | 22.61 | air |  |
| 11 | 31.568 | 0.7 | 1.91082 / 35.25 | element 6 |
| 12 | 12.768 | 3.6 | 1.64769 / 33.79 | element 7 |
| 13 | -158.303 | 1.5 | air |  |
| 14 | infinity | 4.67 | air | stop |
| 15 | 76.82 | 2.23 | 1.603 / 65.44 | element 8 |
| 16 | -24.516 | 0.15 | air |  |
| 17 | -51.221 | 0.7 | 1.90366 / 31.32 | element 9 |
| 18 | 31.308 | 0.1 | air |  |
| 19 | 25.736 | 2 | 1.8081 / 22.76 | element 10 |
| 20 | 276.287 | 1.8 | air |  |
| 21 | -113.365 | 0.75 | 1.91082 / 35.25 | element 11 |
| 22 | 38.04 | 2.99 | air |  |
| 23 | 15.068 | 2.89 | 1.55332 / 71.68 | element 12, asphere |
| 24 | 83.964 | 0.16 | air | asphere |
| 25 | 17.947 | 0.7 | 1.788 / 47.37 | element 13 |
| 26 | 10.3 | 4.8 | 1.497 / 81.61 | element 14 |
| 27 | 89.426 | 0.15 | air |  |
| 28 | 27.065 | 4.78 | 1.437 / 95.1 | element 15 |
| 29 | -16.156 | 0.48 | air |  |
| 30 | -42.801 | 1.14 | 1.6935 / 53.21 | element 16 |
| 31 | 21.308 | 4.46 | 1.437 / 95.1 | element 17 |
| 32 | -16.301 | 0 | air |  |
| 33 | -16.301 | 1.02 | 1.58313 / 59.38 | element 18 |
| 34 | -71.361 | 15.73 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.75 | -2.98949E-05 | 1.35148E-07 | -5.04561E-10 | 1.0366E-12 | -9.63544E-16 |
| 4 | -0.872 | -1.42375E-05 | 2.22844E-07 | -1.43145E-09 | 5.15792E-12 | -2.08995E-14 |
| 23 | 0 | -1.46372E-06 | 2.01907E-07 | 1.08339E-09 | 3.63691E-11 | -4.4041E-14 |
| 24 | 0 | 5.63308E-05 | 3.80425E-07 | 2.67981E-09 | 3.93847E-11 | 0 |
| 34 | 0 | 1.20535E-04 | 6.0085E-07 | -4.19104E-09 | 1.12503E-10 | -7.93015E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.0286 | printed | TABLE-US-00022 or the text next to it |
| ih | image height of the chief ray, magnitude | 57.365 deg | 10.4 | mm | 0.208 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
