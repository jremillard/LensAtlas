# Reproduction lens for a close object, 12 elements, 69.72 mm, magnification 0.16, NA 0.03

- lens: US10162163B2/table-13
- source: US10162163B2
- example: TABLE-US-00013 in text.md
- type: reproduction lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 69.72
- numerical_aperture: 0.03
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 12 elements and 10 aspheric
surfaces. The focal length is 69.72 mm, the magnification -0.16 and the numerical aperture on the
side of the object 0.03.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.2678 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.03.
- Field: object heights up to 50.0625.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.293 | 18.93 | 1.91082 / 35.25 | element 1 |
| 2 | -279.220 | 0.5 | air |  |
| 3 | 60.002 | 20 | 1.91082 / 35.25 | element 2 |
| 4 | 70.444 | 35.53 | air |  |
| 5 | 78.452 | 4.5 | 1.70154 / 41.24 | element 3 |
| 6 | 10.629 | 10.47 | air |  |
| 7 | 46.386 | 3 | 1.53366 / 55.96 | element 4, asphere |
| 8 | -68.282 | 0.1 | air | asphere |
| 9 | 11.418 | 1.5 | 1.72047 / 34.71 | element 5 |
| 10 | 8.425 | 3.57 | air |  |
| 11 | infinity | 1.08 | air | stop |
| 12 | -29.889 | 3.13 | 1.53366 / 55.96 | element 6, asphere |
| 13 | -13.747 | 0.4 | air | asphere |
| 14 | -16.912 | 1 | 1.72047 / 34.71 | element 7 |
| 15 | 95.296 | 5.15 | 1.61800 / 63.33 | element 8 |
| 16 | -11.340 | 0.1 | air |  |
| 17 | 19.476 | 5.04 | 1.49700 / 81.61 | element 9, asphere |
| 18 | -50.350 | 4.47 | air | asphere |
| 19 | 67.721 | 2.11 | 1.59551 / 39.24 | element 10 |
| 20 | 19.044 | 3.03 | air |  |
| 21 | -51.602 | 2.82 | 1.53366 / 55.96 | element 11, asphere |
| 22 | -30.000 | 5.2 | air | asphere |
| 23 | 64.480 | 5 | 1.53366 / 55.96 | element 12, asphere |
| 24 | 42.674 | 3.07 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 26 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -2.00996E-05 | 0 | 0 |
| 8 | 0 | 1.73466E-05 | 0 | 0 |
| 12 | 0 | 9.05171E-12 | 2.95906E-08 | 0 |
| 13 | -2.626 | -1.95247E-05 | 7.51228E-07 | 0 |
| 17 | 0 | -4.30248E-05 | -5.77162E-08 | 0 |
| 18 | 0 | -1.0466E-04 | 1.38884E-07 | 0 |
| 21 | 0 | -1.97625E-04 | 0 | 0 |
| 22 | 0 | -1.56973E-04 | 6.09484E-07 | 0 |
| 23 | 0 | -2.57765E-04 | -8.40124E-07 | 0 |
| 24 | 0 | -1.35545E-04 | -1.83247E-06 | 1.06712E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 69.72 | mm | 0.279 | printed | TABLE-US-00013 or the text next to it |
| m | magnification |  | -0.16 |  | 0.0014 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 130.9 | mm | 0.785 | printed | TABLE-US-00024 |
| f_element11 | focal length of element 11 in air |  | 128.5 | mm | 0.771 | printed | TABLE-US-00024 |
| f_element12 | focal length of element 12 in air |  | -257 | mm | 1.54 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 2.24, 0.26 and 0.21
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 30 mm, object height 50.5
  mm, diameter of the stop 7.4 mm, greatest angle of a central ray at the image 11.6 degrees. This
  file gives 30.27, 50.06, 7.76 (filled by the rays at the printed numerical aperture) and 11.6.
