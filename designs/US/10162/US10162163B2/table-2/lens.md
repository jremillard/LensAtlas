# Reproduction lens for a close object, 14 elements, 44.32 mm, magnification 0.43, NA 0.09

- lens: US10162163B2/table-2
- source: US10162163B2
- example: TABLE-US-00002 in text.md
- type: reproduction lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.32
- numerical_aperture: 0.09
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 14 elements and 10 aspheric
surfaces. The focal length is 44.32 mm, the magnification -0.43 and the numerical aperture on the
side of the object 0.09.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60.1468 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.09.
- Field: object heights up to 50.4186.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 377.433 | 16.86 | 1.91082 / 35.25 | element 1 |
| 2 | -237.980 | 2.98 | air |  |
| 3 | -1694.134 | 9.85 | 1.91082 / 35.25 | element 2 |
| 4 | -202.477 | 39.72 | air |  |
| 5 | -42.627 | 1.5 | 1.58360 / 30.33 | element 3, asphere |
| 6 | 45.039 | 7.96 | air | asphere |
| 7 | 43.331 | 9.99 | 1.49700 / 81.61 | element 4 |
| 8 | -56.813 | 17.24 | air |  |
| 9 | -361.698 | 4.32 | 1.84666 / 23.78 | element 5 |
| 10 | -33.358 | 1.5 | 1.72047 / 34.71 | element 6 |
| 11 | 52.546 | 1.73 | air |  |
| 12 | infinity | -1.44 | air | stop |
| 13 | 29.222 | 6.56 | 1.53366 / 55.96 | element 7, asphere |
| 14 | -29.001 | 0.14 | air | asphere |
| 15 | -35.383 | 1.5 | 1.72047 / 34.71 | element 8 |
| 16 | 43.110 | 5.04 | 1.61800 / 63.33 | element 9 |
| 17 | -105.508 | 3.04 | air |  |
| 18 | 46.444 | 6.28 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -95.376 | 0.66 | air | asphere |
| 20 | 26.957 | 5.94 | 1.72000 / 43.69 | element 11 |
| 21 | 74.146 | 1.26 | air |  |
| 22 | 80.705 | 1.67 | 1.58313 / 59.38 | element 12 |
| 23 | 17.871 | 11.59 | air |  |
| 24 | -54.446 | 4.5 | 1.53366 / 55.96 | element 13, asphere |
| 25 | -35.275 | 10.96 | air | asphere |
| 26 | -23.921 | 5 | 1.53366 / 55.96 | element 14, asphere |
| 27 | 189.880 | 2.65 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 29 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 2.75959E-06 | -2.04244E-09 | 0 |
| 6 | -4.08 | 1.32287E-05 | -1.86495E-09 | 0 |
| 13 | 0 | -5.34344E-06 | 6.00899E-09 | 0 |
| 14 | 0.114 | 1.07687E-05 | 1.85906E-09 | 0 |
| 18 | -1.062 | 3.56994E-06 | -1.2292E-09 | 0 |
| 19 | -16.18 | -4.68878E-06 | 1.3874E-08 | 0 |
| 24 | 4.377 | -2.82666E-05 | 0 | 0 |
| 25 | 0 | -1.92952E-05 | 0 | 0 |
| 26 | 0.41 | 9.98299E-06 | 6.95543E-09 | 0 |
| 27 | 0 | -2.11662E-05 | 1.18435E-08 | -5.36504E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.32 | mm | 0.177 | printed | TABLE-US-00002 or the text next to it |
| m | magnification |  | -0.43 |  | 0.0017 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 162.4 | mm | 0.974 | printed | TABLE-US-00024 |
| f_element13 | focal length of element 13 in air |  | 173.5 | mm | 1.04 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | -39.5 | mm | 0.237 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.86, 0.33 and 0.02
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 60 mm, object height 50.5
  mm, diameter of the stop 21.6 mm, greatest angle of a central ray at the image 24 degrees. This
  file gives 60.15, 50.42, 22.65 (filled by the rays at the printed numerical aperture) and 23.4.
