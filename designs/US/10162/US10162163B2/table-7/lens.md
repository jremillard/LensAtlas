# Reproduction lens for a close object, 14 elements, 46.48 mm, magnification 0.4, NA 0.05

- lens: US10162163B2/table-7
- source: US10162163B2
- example: TABLE-US-00007 in text.md
- type: reproduction lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 46.48
- numerical_aperture: 0.05
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 14 elements and 10 aspheric
surfaces. The focal length is 46.48 mm, the magnification -0.4 and the numerical aperture on the
side of the object 0.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 76.1858 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.05.
- Field: object heights up to 50.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 809.519 | 15.5 | 1.73077 / 40.51 | element 1 |
| 2 | -211.448 | 1.75 | air |  |
| 3 | -182259.026 | 12.52 | 1.62041 / 60.29 | element 2 |
| 4 | -155.307 | 53.42 | air |  |
| 5 | -35.463 | 1.53 | 1.58360 / 30.33 | element 3, asphere |
| 6 | 99.984 | 5.96 | air | asphere |
| 7 | 63.281 | 5.91 | 1.49700 / 81.61 | element 4 |
| 8 | -55.037 | 15.25 | air |  |
| 9 | 87.469 | 3.37 | 1.84666 / 23.78 | element 5 |
| 10 | -70.150 | 1.65 | 1.72047 / 34.71 | element 6 |
| 11 | 33.296 | 1.39 | air |  |
| 12 | infinity | 0.25 | air | stop |
| 13 | 27.960 | 4.57 | 1.53366 / 55.96 | element 7, asphere |
| 14 | -33.555 | 0.1 | air | asphere |
| 15 | -66.002 | 2.53 | 1.72047 / 34.71 | element 8 |
| 16 | 25.355 | 4.02 | 1.61800 / 63.33 | element 9 |
| 17 | 216.000 | 0.1 | air |  |
| 18 | 96.150 | 4.11 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -59.233 | 1.94 | air | asphere |
| 20 | 23.183 | 5.11 | 1.72000 / 43.69 | element 11 |
| 21 | 125.863 | 1.18 | air |  |
| 22 | 85.260 | 1.64 | 1.58313 / 59.38 | element 12 |
| 23 | 15.736 | 11.63 | air |  |
| 24 | -196.157 | 3.95 | 1.53366 / 55.96 | element 13, asphere |
| 25 | -71.846 | 11.15 | air | asphere |
| 26 | -19.319 | 5 | 1.53366 / 55.96 | element 14, asphere |
| 27 | -248.081 | 3.45 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 29 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 8.13136E-06 | -5.31392E-09 | 0 |
| 6 | 0 | 1.4426E-05 | 2.49441E-10 | 0 |
| 13 | 0 | -1.27107E-05 | -7.33241E-09 | 0 |
| 14 | -0.873 | 3.56248E-06 | -1.73093E-09 | 0 |
| 18 | -12.398 | 2.8762E-06 | 8.91012E-09 | 0 |
| 19 | 0 | -9.51161E-06 | 2.46205E-10 | 0 |
| 24 | 0 | -5.8315E-06 | 0 | 0 |
| 25 | 0 | 2.5984E-06 | 0 | 0 |
| 26 | 0.108 | 3.78586E-05 | -1.58747E-08 | 0 |
| 27 | 0 | -1.66449E-05 | 1.44247E-08 | -1.2986E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.48 | mm | 0.186 | printed | TABLE-US-00007 or the text next to it |
| m | magnification |  | -0.4 |  | 0.002 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 230.9 | mm | 1.39 | printed | TABLE-US-00024 |
| f_element13 | focal length of element 13 in air |  | 210.1 | mm | 1.26 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | -39.6 | mm | 0.238 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.62, 0.23 and 0.04
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 76 mm, object height 50.5
  mm, diameter of the stop 14.2 mm, greatest angle of a central ray at the image 22.8 degrees. This
  file gives 76.19, 50.30, 13.71 (filled by the rays at the printed numerical aperture) and 22.0.
