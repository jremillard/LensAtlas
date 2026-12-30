# Reproduction lens for a close object, 14 elements, 45.88 mm, magnification 0.4, NA 0.05

- lens: US10162163B2/table-6
- source: US10162163B2
- example: TABLE-US-00006 in text.md
- type: reproduction lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 45.88
- numerical_aperture: 0.05
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 14 elements and 10 aspheric
surfaces. The focal length is 45.88 mm, the magnification -0.4 and the numerical aperture on the
side of the object 0.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 70.0832 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.05.
- Field: object heights up to 50.45.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1574.091 | 15.27 | 1.73077 / 40.51 | element 1 |
| 2 | -188.507 | 1.5 | air |  |
| 3 | -66763.325 | 12.08 | 1.62041 / 60.29 | element 2 |
| 4 | -154.464 | 55.5 | air |  |
| 5 | -32.334 | 1.52 | 1.58360 / 30.33 | element 3, asphere |
| 6 | 113.928 | 6.45 | air | asphere |
| 7 | 58.638 | 5.37 | 1.49700 / 81.61 | element 4 |
| 8 | -55.039 | 11.66 | air |  |
| 9 | 96.850 | 3.32 | 1.84666 / 23.78 | element 5 |
| 10 | -62.731 | 1.75 | 1.72047 / 34.71 | element 6 |
| 11 | 34.937 | 1.31 | air |  |
| 12 | infinity | 0.97 | air | stop |
| 13 | 28.847 | 4.81 | 1.53366 / 55.96 | element 7, asphere |
| 14 | -32.529 | 0.1 | air | asphere |
| 15 | -57.290 | 3.42 | 1.72047 / 34.71 | element 8 |
| 16 | 27.067 | 4.5 | 1.61800 / 63.33 | element 9 |
| 17 | 510.324 | 0.1 | air |  |
| 18 | 83.849 | 4.32 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -62.852 | 1.44 | air | asphere |
| 20 | 23.697 | 5.27 | 1.72000 / 43.69 | element 11 |
| 21 | 113.073 | 1.19 | air |  |
| 22 | 102.126 | 1.65 | 1.58313 / 59.38 | element 12 |
| 23 | 16.600 | 11.6 | air |  |
| 24 | -275.425 | 3.98 | 1.53366 / 55.96 | element 13, asphere |
| 25 | -79.530 | 11.13 | air | asphere |
| 26 | -20.965 | 5 | 1.53366 / 55.96 | element 14, asphere |
| 27 | -1581.442 | 3.39 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 29 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 8.30055E-06 | -5.54126E-09 | 0 |
| 6 | 0 | 1.53178E-05 | 1.08291E-10 | 0 |
| 13 | 0 | -9.32884E-06 | 1.18578E-09 | 0 |
| 14 | -1.053 | 4.08045E-06 | 4.95261E-11 | 0 |
| 18 | -18.602 | 2.87116E-06 | -4.65144E-09 | 0 |
| 19 | 0 | -9.57505E-06 | 4.22772E-10 | 0 |
| 24 | 0 | -6.32628E-06 | 0 | 0 |
| 25 | 0 | 4.60539E-06 | 0 | 0 |
| 26 | 0.232 | 2.93882E-05 | -1.18611E-08 | 0 |
| 27 | 0 | -1.9689E-05 | 3.44237E-09 | -7.42664E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.88 | mm | 0.184 | printed | TABLE-US-00006 or the text next to it |
| m | magnification |  | -0.4 |  | 0.0016 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 231.2 | mm | 1.39 | printed | TABLE-US-00024 |
| f_element13 | focal length of element 13 in air |  | 208.1 | mm | 1.25 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | -39.9 | mm | 0.239 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.62, 0.21 and 0.04
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 70 mm, object height 50.5
  mm, diameter of the stop 13.9 mm, greatest angle of a central ray at the image 22.6 degrees. This
  file gives 70.08, 50.45, 13.42 (filled by the rays at the printed numerical aperture) and 21.8.
