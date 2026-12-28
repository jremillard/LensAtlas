# Wide-angle lens, 15 elements, 24.48 mm, f/1.41

- lens: US9952416B2/example-1
- source: US9952416B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.48
- f_number: 1.41
- half_field_deg: 45.69
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical
apparatus including the same". It has 15 elements and 4 aspheric surfaces. The focal length is 24.48
mm at f/1.41, with a half field of 45.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.685 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.982 | 1.55 | 1.48749 / 70.23 | element 1 |
| 2 | 31.093 | 11.04 | air |  |
| 3 | 70.066 | 2.06 | 1.497 / 81.61 | element 2, asphere |
| 4 | 23.874 | 20.9 | air | conic |
| 5 | -44.198 | 2 | 1.58267 / 46.42 | element 3 |
| 6 | -364.034 | 0.41 | air |  |
| 7 | 121.274 | 10 | 1.84666 / 23.78 | element 4 |
| 8 | -143.318 | 4.33 | air |  |
| 9 | 53.195 | 8.29 | 1.6968 / 55.53 | element 5 |
| 10 | -49.889 | 1.51 | 1.80518 / 25.42 | element 6 |
| 11 | 231.869 | 5.78 | air |  |
| 12 | -45.268 | 1.52 | 1.69895 / 30.13 | element 7 |
| 13 | 46.454 | 8.54 | 1.497 / 81.61 | element 8 |
| 14 | -77.694 | 0.4 | air |  |
| 15 | 90.149 | 8 | 1.84666 / 23.78 | element 9 |
| 16 | -78.759 | 1.2 | air |  |
| 17 | infinity | 6.06 | air | stop |
| 18 | 29.688 | 9.46 | 1.497 / 81.61 | element 10, asphere |
| 19 | 155.316 | 0.4 | air | asphere |
| 20 | 32.436 | 9.37 | 1.43875 / 94.93 | element 11 |
| 21 | -61.296 | 1.5 | 1.64769 / 33.79 | element 12 |
| 22 | 31.26 | 4.02 | air |  |
| 23 | -106.774 | 1.5 | 1.88202 / 37.22 | element 13 |
| 24 | 543.118 | 4.81 | air | asphere |
| 25 | 54.28 | 12.5 | 1.43875 / 94.93 | element 14 |
| 26 | -30.008 | 5.54 | air |  |
| 27 | -41.745 | 2 | 1.68893 / 31.07 | element 15 |
| 28 | -130.259 | 6.91 | air |  |
| 29 | infinity | 2.4 | 1.51633 / 64.14 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.731E-07 | 7.04995E-10 | -1.9707E-13 | 2.503E-16 |
| 4 | -0.552 | 0 | 0 | 0 | 0 |
| 18 | 0 | 8.4121E-07 | -6.2195E-10 | 2.00464E-12 | -4.10109E-17 |
| 19 | 0 | -2.3641E-07 | -7.81928E-09 | 9.23546E-12 | -3.63943E-15 |
| 24 | 0 | 2.16711E-05 | 2.40883E-08 | 5.51538E-11 | -1.85095E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.48 | mm | 0.0979 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.685 deg | 22.5 | mm | 0.45 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
