# Reproduction lens for a close object, 14 elements, 57.11 mm, magnification 0.33, NA 0.07

- lens: US10162163B2/table-8
- source: US10162163B2
- example: TABLE-US-00008 in text.md
- type: reproduction lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 57.11
- numerical_aperture: 0.07
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 14 elements and 10 aspheric
surfaces. The focal length is 57.11 mm, the magnification -0.33 and the numerical aperture on the
side of the object 0.07.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.0365 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.07.
- Field: object heights up to 50.5152.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.364 | 16.01 | 1.91082 / 35.25 | element 1 |
| 2 | -977.024 | 23.48 | air |  |
| 3 | 259.518 | 7.58 | 1.91082 / 35.25 | element 2 |
| 4 | -1370.022 | 44.07 | air |  |
| 5 | -65.913 | 1 | 1.58360 / 30.33 | element 3, asphere |
| 6 | 23.807 | 11.23 | air | asphere |
| 7 | 51.650 | 4.9 | 1.49700 / 81.61 | element 4 |
| 8 | -32.981 | 5.65 | air |  |
| 9 | -77.439 | 2.63 | 1.84666 / 23.78 | element 5 |
| 10 | -26.423 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 204.574 | 0.76 | air |  |
| 12 | infinity | -0.46 | air | stop |
| 13 | 49.832 | 4.22 | 1.53366 / 55.96 | element 7, asphere |
| 14 | -24.204 | 0.3 | air | asphere |
| 15 | -25.551 | 0.7 | 1.72047 / 34.71 | element 8 |
| 16 | 95.296 | 3.75 | 1.61800 / 63.33 | element 9 |
| 17 | -33.299 | 0.1 | air |  |
| 18 | 68.048 | 4.5 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -67.440 | 1.89 | air | asphere |
| 20 | 24.298 | 4.5 | 1.78590 / 44.20 | element 11 |
| 21 | 38.831 | 1.4 | air |  |
| 22 | 32.697 | 2.01 | 1.59551 / 39.24 | element 12 |
| 23 | 15.131 | 8.33 | air |  |
| 24 | -24.252 | 3.77 | 1.53366 / 55.96 | element 13, asphere |
| 25 | -30.000 | 8.68 | air | asphere |
| 26 | -294.255 | 5 | 1.53366 / 55.96 | element 14, asphere |
| 27 | 40.862 | 3 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 29 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | -1.92165E-05 | 1.09278E-08 | 0 |
| 6 | -1.074 | 2.02385E-05 | 2.59222E-08 | 0 |
| 13 | 0 | -1.16004E-06 | -2.51732E-08 | 0 |
| 14 | 0.216 | -1.64308E-06 | 3.04689E-08 | 0 |
| 18 | -8.723 | -2.47687E-05 | -3.20757E-08 | 0 |
| 19 | 0 | -2.25112E-05 | -4.19122E-08 | 0 |
| 24 | 0 | 2.37416E-05 | 0 | 0 |
| 25 | 0 | 4.15526E-05 | 0 | 0 |
| 26 | 0 | -6.91467E-05 | 9.28415E-08 | 0 |
| 27 | 0 | -7.1872E-05 | 4.49954E-08 | 1.5978E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.11 | mm | 0.228 | printed | TABLE-US-00008 or the text next to it |
| m | magnification |  | -0.33 |  | 0.0013 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 146.5 | mm | 0.879 | printed | TABLE-US-00024 |
| f_element13 | focal length of element 13 in air |  | -307.4 | mm | 1.84 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | -66.9 | mm | 0.401 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.73, 0.06 and 0.35
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 30 mm, object height 50.5
  mm, diameter of the stop 18.1 mm, greatest angle of a central ray at the image 25 degrees. This
  file gives 30.04, 50.52, 19.35 (filled by the rays at the printed numerical aperture) and 25.0.
