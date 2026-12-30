# Reproduction lens for a close object, 14 elements, 44.83 mm, magnification 0.43, NA 0.09

- lens: US10162163B2/table-1
- source: US10162163B2
- example: TABLE-US-00001 in text.md
- type: reproduction lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.83
- numerical_aperture: 0.09
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 14 elements and 10 aspheric
surfaces. The focal length is 44.83 mm, the magnification -0.43 and the numerical aperture on the
side of the object 0.09.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60.0449 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.09.
- Field: object heights up to 50.3953.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 290.230 | 16.85 | 1.91082 / 35.25 | element 1 |
| 2 | -286.471 | 1.5 | air |  |
| 3 | -4871.735 | 9.9 | 1.91082 / 35.25 | element 2 |
| 4 | -219.148 | 41.06 | air |  |
| 5 | -41.687 | 1.5 | 1.58360 / 30.33 | element 3, asphere |
| 6 | 46.368 | 8.17 | air | asphere |
| 7 | 44.400 | 9.66 | 1.49700 / 81.61 | element 4 |
| 8 | -55.892 | 15.38 | air |  |
| 9 | -323.128 | 4.44 | 1.84666 / 23.78 | element 5 |
| 10 | -32.362 | 1.5 | 1.72047 / 34.71 | element 6 |
| 11 | 53.552 | 1.68 | air |  |
| 12 | infinity | -1.32 | air | stop |
| 13 | 30.518 | 6.58 | 1.53366 / 55.96 | element 7, asphere |
| 14 | -27.831 | 0.18 | air | asphere |
| 15 | -33.267 | 1.5 | 1.72047 / 34.71 | element 8 |
| 16 | 46.956 | 5.22 | 1.61800 / 63.33 | element 9 |
| 17 | -83.952 | 4.32 | air |  |
| 18 | 47.816 | 6.84 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -87.060 | 0.62 | air | asphere |
| 20 | 27.830 | 5.99 | 1.72000 / 43.69 | element 11 |
| 21 | 70.475 | 1.26 | air |  |
| 22 | 78.102 | 1.67 | 1.58313 / 59.38 | element 12 |
| 23 | 18.075 | 11.55 | air |  |
| 24 | -49.380 | 4.5 | 1.53366 / 55.96 | element 13, asphere |
| 25 | -32.783 | 10.93 | air | asphere |
| 26 | -26.910 | 5 | 1.53366 / 55.96 | element 14, asphere |
| 27 | 104.671 | 2.5 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 29 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 2.5778E-06 | -3.39251E-09 | 0 |
| 6 | -5.402 | 1.40958E-05 | -5.92552E-09 | 0 |
| 13 | 0 | -5.14399E-06 | 7.6832E-09 | 0 |
| 14 | 0.357 | 1.27446E-05 | 8.18251E-09 | 0 |
| 18 | -1.248 | 3.36805E-06 | 3.20443E-09 | 0 |
| 19 | -7.306 | -5.2366E-06 | 1.75914E-08 | 0 |
| 24 | -1.685 | -4.14372E-05 | 0 | 0 |
| 25 | 0 | -2.49691E-05 | 0 | 0 |
| 26 | 0.345 | 5.54883E-07 | 2.92551E-09 | 0 |
| 27 | 0 | -2.24294E-05 | 6.07817E-09 | -3.27821E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.83 | mm | 0.179 | printed | TABLE-US-00001 or the text next to it |
| m | magnification |  | -0.43 |  | 0.0017 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 160.5 | mm | 0.963 | printed | TABLE-US-00024 |
| f_element13 | focal length of element 13 in air |  | 167 | mm | 1 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | -39.6 | mm | 0.238 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.84, 0.09 and 0.07
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 60 mm, object height 50.5
  mm, diameter of the stop 21.4 mm, greatest angle of a central ray at the image 24 degrees. This
  file gives 60.04, 50.40, 22.46 (filled by the rays at the printed numerical aperture) and 23.5.
