# Reproduction lens for a close object, 14 elements, 44.12 mm, magnification 0.4, NA 0.08

- lens: US10162163B2/table-5
- source: US10162163B2
- example: TABLE-US-00005 in text.md
- type: reproduction lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 44.12
- numerical_aperture: 0.08
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 14 elements and 10 aspheric
surfaces. The focal length is 44.12 mm, the magnification -0.4 and the numerical aperture on the
side of the object 0.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 59.8554 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.08.
- Field: object heights up to 50.325.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9187931.290 | 16.14 | 1.73077 / 40.51 | element 1 |
| 2 | -171.745 | 1.5 | air |  |
| 3 | -577900.449 | 13.86 | 1.62041 / 60.29 | element 2 |
| 4 | -142.408 | 55.61 | air |  |
| 5 | -30.718 | 1.5 | 1.58360 / 30.33 | element 3, asphere |
| 6 | 83.213 | 7.52 | air | asphere |
| 7 | 54.905 | 6.71 | 1.49700 / 81.61 | element 4 |
| 8 | -47.115 | 4.78 | air |  |
| 9 | 159.227 | 4.47 | 1.84666 / 23.78 | element 5 |
| 10 | -46.111 | 1.5 | 1.72047 / 34.71 | element 6 |
| 11 | 42.181 | 1.98 | air |  |
| 12 | infinity | -0.5 | air | stop |
| 13 | 31.466 | 6.97 | 1.53366 / 55.96 | element 7, asphere |
| 14 | -30.402 | 0.1 | air | asphere |
| 15 | -42.088 | 1.5 | 1.72047 / 34.71 | element 8 |
| 16 | 35.055 | 5.79 | 1.61800 / 63.33 | element 9 |
| 17 | -162.060 | 0.1 | air |  |
| 18 | 79.437 | 6.27 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -56.262 | 0.47 | air | asphere |
| 20 | 26.495 | 5.93 | 1.72000 / 43.69 | element 11 |
| 21 | 71.583 | 1.19 | air |  |
| 22 | 79.040 | 1.67 | 1.58313 / 59.38 | element 12 |
| 23 | 17.489 | 11.31 | air |  |
| 24 | -939.434 | 3.72 | 1.53366 / 55.96 | element 13, asphere |
| 25 | -78.289 | 10.98 | air | asphere |
| 26 | -17.724 | 5 | 1.53366 / 55.96 | element 14, asphere |
| 27 | -160.121 | 2.93 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 29 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 1.08837E-05 | -8.31696E-09 | 0 |
| 6 | 0 | 1.90152E-05 | 5.92495E-09 | 0 |
| 13 | 0 | -1.15501E-05 | -3.81941E-11 | 0 |
| 14 | -0.638 | 2.45955E-06 | -3.83848E-09 | 0 |
| 18 | -4.28 | 4.86399E-06 | 2.54101E-09 | 0 |
| 19 | 0 | -3.26843E-06 | 6.66087E-09 | 0 |
| 24 | 0 | -2.13531E-05 | 0 | 0 |
| 25 | 0 | -1.70921E-05 | 0 | 0 |
| 26 | -0.167 | 3.02664E-05 | -6.23547E-09 | 0 |
| 27 | 0 | -1.60019E-05 | -1.14301E-09 | -6.64954E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.12 | mm | 0.176 | printed | TABLE-US-00005 or the text next to it |
| m | magnification |  | -0.4 |  | 0.0016 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 235 | mm | 1.41 | printed | TABLE-US-00024 |
| f_element13 | focal length of element 13 in air |  | 159.8 | mm | 0.959 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | -37.8 | mm | 0.227 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.66, 0.74 and 0.43
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 60 mm, object height 50.5
  mm, diameter of the stop 21.4 mm, greatest angle of a central ray at the image 22.5 degrees. This
  file gives 59.86, 50.33, 21.46 (filled by the rays at the printed numerical aperture) and 21.7.
